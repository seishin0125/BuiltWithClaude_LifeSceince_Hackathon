"""
Phase 5 — disease-axis reversal rate
Per-KO %-return toward healthy along the disease axis.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: e8b88793-7940-4d3f-b0fa-09292fd50c8a
Declared inputs: [['sig_aligned.csv', '8794ace4-a239-4374-b661-1751c0507ca9'], ['pert_meta_aligned.csv', '98ebf876-0987-45f6-87a5-6651bca8e2bf'], ['pbmc_sezary_final.h5ad', '425e84c0-63f3-45a4-9eee-bbad6131990d'], ['K_sig.npy', '38c0c0ff-e9ce-4a1f-a3ae-7f6098cc3c45']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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

sig = pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/45bc23ba-09de-4c34-ac47-cccaaca09060/v8794ace4_sig_aligned.csv")
D = sig["logFC"].values.astype(np.float64)
K = np.load("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/1cc6c47c-e7c9-4344-988b-698e30f58eda/v38c0c0ff_K_sig.npy")
meta = pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/d8c21902-2557-4b79-b956-1a86d58e03ef/v98ebf876_pert_meta_aligned.csv", low_memory=False)

DD = float(D @ D)
proj = (K @ D) / DD
pct_reversal = -proj * 100.0
meta = meta.copy()
meta["pct_reversal"] = pct_reversal
meta["residual_disease_pct"] = (1 + proj) * 100.0

ok = (meta.ontarget_significant == True) & (meta.n_cells_target >= 50) & (meta.n_downstream >= 5)
mf = meta[ok]

g = mf.groupby("target_contrast_gene_name")["pct_reversal"].agg(["max", "mean", "count"]).sort_values("max", ascending=False)
focus = ["STAT3", "STAT5B", "IL2RB", "VAV1", "MAPK1", "NSD1", "NSD2", "EP300", "PHF6", "MBD3", "DDX5", "TNFRSF1A"]
gf = g.reindex([x for x in focus if x in g.index]).sort_values("max")
gtop = g.head(10).sort_values("max")

fig, axes = plt.subplots(1, 2, figsize=(15, 6), sharex=True)
for ax, data, title, col in [(axes[0], gf, "Candidate genes (n=12)", '#c0392b'),
                              (axes[1], gtop, "Top-10 movers (all KOs)", '#2c7fb8')]:
    for i, (gene, row) in enumerate(data.iterrows()):
        res = 100 - row["max"]
        ax.plot([100, res], [i, i], color=col, lw=2.5, zorder=2, solid_capstyle="round")
        ax.scatter(res, i, s=90, color=col, edgecolors="black", lw=0.8, zorder=3)
        ax.text(res - 0.3, i, f"−{row['max']:.1f}%", ha="right", va="center", fontsize=7.5, fontweight="bold")
    ax.axvline(100, color="#7f2f2f", lw=1.5, alpha=0.7)
    ax.axvline(0, color="#1a5276", lw=1.5, alpha=0.7)
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels(data.index, fontstyle="italic", fontsize=9)
    ax.set_title(title, fontsize=10)
    ax.set_xlim(-5, 105)
    ax.text(100, len(data) - 0.3, "disease\n100%", ha="center", va="bottom", fontsize=8, color="#7f2f2f", fontweight="bold")
    ax.text(0, len(data) - 0.3, "healthy\n0%", ha="center", va="bottom", fontsize=8, color="#1a5276", fontweight="bold")
    ax.set_xlabel("disease-axis position (0% = healthy, 100% = SS disease state)")
    ax.grid(axis="x", alpha=0.3)
fig.suptitle("How far each single-gene KO shifts CD4 T cells back toward healthy (best culture condition)\n"
             "Arrow = from disease (100%) to post-KO position. Single KOs move only a few % — SS is polygenic; one gene can't reverse it all",
             fontsize=11, y=1.02)
fig.tight_layout()
fig.savefig("pct_reversal_axis.png", dpi=140, bbox_inches="tight")
plt.close(fig)
print("regenerated (English)")