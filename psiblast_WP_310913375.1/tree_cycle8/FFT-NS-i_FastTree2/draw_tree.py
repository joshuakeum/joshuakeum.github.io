"""Circular (ETE3) tree with an outer colour-box ring showing PSI-BLAST pE.

usage: QT_QPA_PLATFORM=offscreen python draw_tree.py <tree.nwk> <pE.csv> <out_prefix>
"""
import csv
import sys

import matplotlib
import seaborn as sns
from matplotlib import cm, colors
from ete3 import Tree, TreeStyle, NodeStyle, RectFace, TextFace

QUERY = "WP_310913375.1"
METHOD = __import__("os").environ.get("MSA_METHOD", "FFT-NS-2")
TREE_METHOD = __import__("os").environ.get("TREE_METHOD", "VeryFastTree")
SCALE_PX = float(__import__("os").environ.get("SCALE_PX", "2200"))


def main(nwk, csv_path, out):
    pe = {r["subject_acc"]: float(r["pE"]) for r in csv.DictReader(open(csv_path))}
    t = Tree(nwk)
    t.set_outgroup(t.get_midpoint_outgroup())  # midpoint rooting

    vmin, vmax = min(pe.values()), max(pe.values())
    norm = colors.Normalize(vmin=vmin, vmax=vmax)
    cmap = sns.color_palette("magma", as_cmap=True)  # continuous seaborn magma
    hexc = lambda v: colors.to_hex(cmap(norm(v)))

    plain = NodeStyle(size=0, hz_line_width=2, vt_line_width=2)
    for n in t.traverse():
        n.set_style(plain)
    missing = 0
    for leaf in t.iter_leaves():
        v = pe.get(leaf.name)
        if v is None:
            missing += 1
            col = "#bbbbbb"
        else:
            col = hexc(v)
        box = RectFace(width=260, height=2, fgcolor=col, bgcolor=col)
        leaf.add_face(box, column=0, position="aligned")
        if leaf.name == QUERY:  # mark the PSI-BLAST query
            q = RectFace(width=160, height=2, fgcolor="red", bgcolor="red")
            leaf.add_face(q, column=1, position="aligned")

    ts = TreeStyle()
    ts.mode = "c"
    ts.arc_start, ts.arc_span = -180, 359
    ts.show_leaf_name = False
    ts.draw_guiding_lines = False
    ts.show_scale = True
    # branch scale: deepest leaf ~1400 px from the root
    ts.scale = SCALE_PX / max(t.get_distance(l) for l in t.iter_leaves())
    ts.min_leaf_separation = 1
    ts.branch_vertical_margin = 0
    ts.title.add_face(TextFace(
        f"PSI-BLAST cycle 8 hits of {QUERY} (n = {len(t)}): MAFFT {METHOD} + "
        f"{TREE_METHOD}, midpoint-rooted", fsize=40, bold=True), column=0)
    # colour-bar legend for the pE ring
    ts.legend_position = 4
    ts.legend.add_face(TextFace("pE = -log10(E)  ", fsize=36), column=0)
    steps = 10
    for i in range(steps + 1):
        v = vmin + (vmax - vmin) * i / steps
        ts.legend.add_face(RectFace(70, 40, hexc(v), hexc(v)), column=i + 1)
        if i % 2 == 0:
            ts.legend.add_face(TextFace(f"{v:.0f}", fsize=26), column=i + 1)
    ts.legend.add_face(TextFace("   red = query", fsize=36, fgcolor="red"),
                       column=steps + 2)

    fmts = {".png": dict(w=5000, dpi=300), ".pdf": dict(w=5000), ".svg": dict(w=5000)}
    exts = __import__("os").environ.get("OUT_EXTS", ".png,.pdf").split(",")
    for ext, kw in ((e, fmts[e]) for e in exts):
        t.render(out + ext, tree_style=ts, units="px", **kw)
    t.write(outfile=out + "_midrooted.nwk")
    print(f"leaves {len(t)}, without pE {missing}, pE range {vmin:.1f}-{vmax:.1f}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
