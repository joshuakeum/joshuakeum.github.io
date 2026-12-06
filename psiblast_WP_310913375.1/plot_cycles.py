"""Plot pE (-log10 E) vs accession curves for every PSI-BLAST cycle, with a
cycle x accession heatmap underneath. Overwrites the same output file.

usage: python plot_cycles.py <workdir> <out.png>
Reads <workdir>/cycle_XX_hittable.txt (NCBI Hit Table, text).
"""
import glob
import os
import re
import sys

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

INCL_E = 1e-15
EXPECT = 1e-5
PE_ZERO = 181.0  # BLAST reports E=0.0 below ~1e-180; plot those at pE=181

COLS = ["qacc", "sacc", "pident", "length", "mismatch", "gapopen",
        "qstart", "qend", "sstart", "send", "evalue", "bitscore"]


def read_hittable(path):
    rows = [l.rstrip("\n").split("\t") for l in open(path)
            if l.strip() and not l.startswith("#")]
    rows = [r[:12] for r in rows if len(r) >= 12]
    df = pd.DataFrame(rows, columns=COLS)
    df["evalue"] = df["evalue"].astype(float)
    # best (lowest) E-value per subject accession
    best = df.groupby("sacc")["evalue"].min()
    pe = best.apply(lambda e: PE_ZERO if e <= 0 else -np.log10(e))
    return pe


def main(workdir, out):
    files = sorted(glob.glob(os.path.join(workdir, "cycle_*_hittable.txt")))
    cycles = [int(re.search(r"cycle_(\d+)_", f).group(1)) for f in files]
    pes = {c: read_hittable(f) for c, f in zip(cycles, files)}
    mat = pd.DataFrame(pes)  # index = acc, columns = cycle

    tpath = os.path.join(workdir, "thresholds.tsv")
    thr = {c: INCL_E for c in cycles}
    if os.path.exists(tpath):
        for l in open(tpath):
            if l.strip():
                k, v = l.split()
                thr[int(k)] = float(v)
    last = cycles[-1]
    # order: latest-cycle rank first, then accessions seen only earlier
    in_last = mat[last].dropna().sort_values(ascending=False).index
    rest = mat.drop(index=in_last).max(axis=1).sort_values(ascending=False).index
    order = list(in_last) + list(rest)
    mat = mat.loc[order]
    x = np.arange(len(order))
    incl_pe = -np.log10(thr[last])

    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(14, 5 + 0.35 * len(cycles) + 2.5), sharex=True,
        gridspec_kw={"height_ratios": [3, max(1.2, 0.35 * len(cycles))],
                     "hspace": 0.22})

    cmap_lines = plt.get_cmap("viridis")
    for i, c in enumerate(cycles):
        # each cycle's curve: its own hits sorted by pE, largest -> smallest
        s = mat[c].dropna().sort_values(ascending=False)
        col = cmap_lines(i / max(1, len(cycles) - 1))
        lw, alpha = (1.8, 1.0) if c == last else (0.9, 0.7)
        n_inc = int((s >= -np.log10(thr[c])).sum())
        ax1.plot(np.arange(len(s)), s.values, color=col, lw=lw, alpha=alpha,
                 label=f"cycle {c}: {len(s)} hits, {n_inc} with E<={thr[c]:g}")
    for k, t in enumerate(sorted(set(thr[c] for c in cycles), reverse=True)):
        cs = [c for c in cycles if thr[c] == t]
        ax1.axhline(-np.log10(t), color=["crimson", "darkorange", "purple"][k % 3],
                    ls="--", lw=1, label=f"inclusion E = {t:g} (pE {-np.log10(t):g}), "
                    + (f"cycle {cs[0]}" if len(cs) == 1 else f"cycles {cs[0]}-{cs[-1]}"))
    ax1.axhline(-np.log10(EXPECT), color="gray", ls=":", lw=1,
                label=f"E threshold = {EXPECT:g}")
    ax1.set_ylabel("pE = -log10(E-value)")
    ax1.set_xlabel("Accession rank within each cycle (pE descending)", fontsize=9)
    ax1.tick_params(labelbottom=True)
    ax1.set_title("PSI-BLAST WP_310913375.1 vs nr_cluster_seq "
                  f"(hitlist 5000, E {EXPECT:g}) - "
                  f"{len(cycles)} cycle(s)")
    ax1.legend(fontsize=8, loc="upper right")
    ax1.grid(alpha=0.3)

    data = mat[cycles].T.values  # rows = cycles
    cmap = plt.get_cmap("viridis").copy()
    cmap.set_bad("#e6e6e6")
    im = ax2.imshow(np.ma.masked_invalid(data), aspect="auto", cmap=cmap,
                    interpolation="nearest", vmin=-np.log10(EXPECT),
                    vmax=np.nanmax(data),
                    extent=(-0.5, len(order) - 0.5, len(cycles) - 0.5, -0.5))
    ax2.set_yticks(range(len(cycles)))
    ax2.set_yticklabels([f"cycle {c}" for c in cycles])
    ax2.set_xlabel(f"Accession (n = {len(order)}; columns in cycle {last} pE "
                   f"descending order, then accessions absent in cycle {last} "
                   "by their max pE)")
    if len(order) <= 60:
        ax2.set_xticks(x)
        ax2.set_xticklabels(order, rotation=90, fontsize=6)
    cb = fig.colorbar(im, ax=[ax1, ax2], fraction=0.02, pad=0.01)
    cb.set_label("pE (gray = not in hit list)")
    cb.ax.axhline(incl_pe, color="crimson", lw=1.5)  # inclusion threshold

    fig.savefig(out + ".tmp.png", dpi=150, bbox_inches="tight")
    os.replace(out + ".tmp.png", out)  # update the same file in place
    mat.to_csv(os.path.join(workdir, "pE_matrix.csv"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
