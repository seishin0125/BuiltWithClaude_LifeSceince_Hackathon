"""
Phase 3 — malignant vs healthy DE volcano
Differential expression volcano.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: cd5bd586-855e-420e-b477-eec645d28f94
Declared inputs: (in-memory state from prior pipeline steps)
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import matplotlib.pyplot as plt, numpy as np, pandas as pd
import matplotlib as mpl

META_GREY = "#888888"


def apply_figure_style(*, frame="open", font=None, sizes=(8, 7, 6), grid=False):
    import matplotlib as mpl
    if frame not in ("open", "boxed", "none"):
        raise ValueError(f"frame must be 'open'|'boxed'|'none', got {frame!r}")

    try:
        import os, sys, glob, matplotlib.font_manager as fm
        fdir = os.path.join(os.environ.get("CONDA_PREFIX") or sys.prefix, "fonts")
        if os.path.isdir(fdir):
            known = {f.fname for f in fm.fontManager.ttflist}
            for f in glob.glob(os.path.join(fdir, "*.ttf")):
                if f not in known:
                    fm.fontManager.addfont(f)
    except Exception:
        pass
    base, secondary, tick = sizes
    boxed = (frame == "boxed")
    rc = {
        "font.family": "sans-serif",
        "font.size": base,
        "axes.labelsize": base,
        "axes.titlesize": base,
        "legend.fontsize": secondary,
        "xtick.labelsize": tick,
        "ytick.labelsize": tick,
        "axes.linewidth": 0.6,
        "xtick.direction": "out", "ytick.direction": "out",
        "xtick.major.size": 3, "ytick.major.size": 3,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "axes.spines.top": boxed, "axes.spines.right": boxed,
        "axes.spines.left": frame != "none", "axes.spines.bottom": frame != "none",
        "axes.grid": bool(grid),
        "legend.frameon": False,
        "figure.dpi": 200,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "axes.titleweight": "normal",
        "axes.titlelocation": "left",
        "axes.labelweight": "normal",
        "lines.linewidth": 1.2,
        "patch.linewidth": 0.6,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    }
    if font:
        rc["font.sans-serif"] = [font, "DejaVu Sans"]
    mpl.rcParams.update(rc)


apply_figure_style()
vol = pd.read_csv("malignant_vs_healthy_DE.csv")
YCAP = 310
vol["y"] = vol.neglog10p.clip(upper=YCAP)
fig, ax = plt.subplots(figsize=(7.5, 6))
sig_up = (vol.logFC > 1) & (vol.pval_adj < 0.05)
sig_dn = (vol.logFC < -1) & (vol.pval_adj < 0.05)
ns = ~(sig_up | sig_dn)
ax.scatter(vol.logFC[ns], vol.y[ns], s=3, color="#cccccc", alpha=0.4, rasterized=True)
ax.scatter(vol.logFC[sig_up], vol.y[sig_up], s=4, color="#c0392b", alpha=0.6, rasterized=True, label=f"Up in Sézary ({int(sig_up.sum())})")
ax.scatter(vol.logFC[sig_dn], vol.y[sig_dn], s=4, color="#2980b9", alpha=0.6, rasterized=True, label=f"Down in Sézary ({int(sig_dn.sum())})")

# 特異的Sézaryマーカーのみラベル(汎用遺伝子は除外)
key_markers = ["KIR3DL2", "TOX", "GATA3", "PLS3", "DNM3", "TWIST1", "CD7"]
info = []
for g in key_markers:
    if g in vol.gene.values:
        row = vol[vol.gene == g].iloc[0]
        info.append((g, row.logFC, min(row.neglog10p, YCAP)))
        ax.scatter([row.logFC], [min(row.neglog10p, YCAP)], s=18, facecolors="none", edgecolors="black", lw=0.7, zorder=5)
# 天井ラベルを縦にずらして右側の空白に配置
ceil = sorted([t for t in info if t[2] > 295], key=lambda t: -t[1])
low = [t for t in info if t[2] <= 295]
ys = np.linspace(285, 215, len(ceil)) if ceil else []
for (g, x, y), ly in zip(ceil, ys):
    ax.annotate(g, xy=(x, y), xytext=(17, ly), fontsize=7, fontstyle="italic", fontweight="bold",
                ha="left", va="center", zorder=6,
                arrowprops=dict(arrowstyle="-", lw=0.4, color="grey", alpha=0.7))
for g, x, y in low:
    ax.annotate(g, (x, y), fontsize=7, fontstyle="italic", fontweight="bold", xytext=(5, 2), textcoords="offset points", zorder=6)
ax.axvline(1, color="grey", ls="--", lw=0.6)
ax.axvline(-1, color="grey", ls="--", lw=0.6)
ax.axhline(-np.log10(0.05), color="grey", ls="--", lw=0.6)
ax.set_xlabel("log2 fold change (malignant Sézary / normal healthy T)")
ax.set_ylabel(f"-log10(adjusted p), capped at {YCAP}")
ax.set_title("DE: malignant Sézary vs normal healthy T cells\n(labeled: canonical Sézary markers)")
ax.legend(frameon=False, loc="upper left", fontsize=7)
ax.set_ylim(-10, YCAP + 15)
fig.tight_layout()
fig.savefig("volcano_malignant.png", dpi=140, bbox_inches="tight")
plt.close(fig)
print("finalized volcano. ceiling markers:", [g for g, _, _ in ceil], "| low:", [g for g, _, _ in low])