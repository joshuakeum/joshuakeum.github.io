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
HL_PE = float(__import__("os").environ.get("HIGHLIGHT_PE", "nan"))  # highlight pE > HL_PE
HL_COLOR = "#00a8a8"  # teal: not in magma, not the query red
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
    hl_on = HL_PE == HL_PE  # not NaN
    if hl_on:
        # a node is "high" if every leaf below it has pE > HL_PE
        for n in t.traverse("postorder"):
            n.add_feature("high", all(c.high for c in n.children) if n.children
                          else pe.get(n.name, -1) > HL_PE)
        hl = NodeStyle(size=0, hz_line_width=2, vt_line_width=2,
                       hz_line_color=HL_COLOR, vt_line_color=HL_COLOR)
    for n in t.traverse():
        n.set_style(hl if hl_on and n.high else plain)
    missing = 0
    for leaf in t.iter_leaves():
        v = pe.get(leaf.name)
        if v is None:
            missing += 1
            col = "#bbbbbb"
        else:
            col = hexc(v)
        if hl_on:  # thin marker band inside the pE ring
            mc = HL_COLOR if leaf.high else "white"
            mark = RectFace(width=70, height=2, fgcolor=mc, bgcolor=mc)
            mark.margin_right = 12
            leaf.add_face(mark, column=0, position="aligned")
        box = RectFace(width=260, height=2, fgcolor=col, bgcolor=col)
        leaf.add_face(box, column=1, position="aligned")
        if leaf.name == QUERY:  # mark the PSI-BLAST query
            q = RectFace(width=160, height=2, fgcolor="red", bgcolor="red")
            leaf.add_face(q, column=2, position="aligned")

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
    if hl_on:
        n_hl = sum(l.high for l in t.iter_leaves())
        ts.legend.add_face(TextFace(f"   teal branches / inner band = pE > {HL_PE:g} "
                                    f"(n = {n_hl})", fsize=36, fgcolor=HL_COLOR),
                           column=steps + 3)

    fmts = {".png": dict(w=5000, dpi=300), ".pdf": dict(w=5000), ".svg": dict(w=5000)}
    exts = __import__("os").environ.get("OUT_EXTS", ".png,.pdf").split(",")
    for ext, kw in ((e, fmts[e]) for e in exts):
        t.render(out + ext, tree_style=ts, units="px", **kw)
    t.write(outfile=out + "_midrooted.nwk")
    print(f"leaves {len(t)}, without pE {missing}, pE range {vmin:.1f}-{vmax:.1f}")
    if hl_on:
        tops = [n for n in t.traverse("preorder") if n.high and not (n.up and n.up.high)]
        sizes = sorted((len(n) for n in tops), reverse=True)
        print(f"pE > {HL_PE:g}: {sum(sizes)} leaves in {len(tops)} maximal all-high groups; "
              f"largest {sizes[:5]}; singletons {sizes.count(1)}")
        with open(out + f"_pE_gt{HL_PE:g}_groups.tsv", "w") as f:
            f.write("group\tsize\taccessions\n")
            for i, n in enumerate(sorted(tops, key=len, reverse=True), 1):
                f.write(f"{i}\t{len(n)}\t{','.join(n.get_leaf_names())}\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
