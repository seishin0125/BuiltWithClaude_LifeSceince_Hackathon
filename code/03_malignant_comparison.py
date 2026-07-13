"""
Phase 3 — malignant Sézary T-cell comparison
Malignant vs healthy comparison panel.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 85750581-4972-46dd-8def-4c26d5ef72cc
Declared inputs: [['pbmc_annotated.h5ad', 'b28dd2c7-11fb-4547-84da-ac46d84c3434']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import scanpy as sc, matplotlib.pyplot as plt, numpy as np, warnings
warnings.filterwarnings("ignore")
import matplotlib as mpl

# skill:figure-style kernel.py (auto-injected on skill load)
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

slim = sc.read_h5ad("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/3adcfd60-8435-488a-9101-f614710f8783/vb28dd2c7_pbmc_annotated.h5ad")

umap = slim.obsm["X_umap"]
obs = slim.obs

fig, axes = plt.subplots(1, 3, figsize=(17, 5.3))
# (a) 悪性 vs 正常のUMAP
ax = axes[0]
groups = {"other": ("#d9d9d9", 0.3), "nonmalignant_T_patient": ("#8e44ad", 0.5),
          "nonmalignant_T_SS": ("#f39c12", 0.5), "normal_T_healthy": ("#2980b9", 0.6),
          "malignant_SS": ("#c0392b", 0.6)}
labels = {"other": "Other (non-T)", "nonmalignant_T_patient": "Non-malig T (patient)",
          "nonmalignant_T_SS": "Non-malig T (SS)", "normal_T_healthy": "Normal T (healthy)",
          "malignant_SS": "Malignant Sézary"}
for g, (c, a) in groups.items():
    m = (obs.malignancy.values == g)
    ax.scatter(umap[m, 0], umap[m, 1], s=1.5, color=c, alpha=a, rasterized=True, label=labels[g])
ax.set_title("Malignant Sézary vs normal T cells"); ax.set_xticks([]); ax.set_yticks([])
lg = ax.legend(markerscale=6, frameon=False, loc="upper right", fontsize=6)
for lh in lg.legend_handles: lh.set_alpha(1)

# (b) SézaryスコアのカラーマップUMAP
ax = axes[1]
sca = ax.scatter(umap[:, 0], umap[:, 1], s=1.5, c=obs.sezary_score, cmap="RdYlBu_r",
                 vmin=-0.5, vmax=1.0, alpha=0.6, rasterized=True)
ax.set_title("Sézary signature score"); ax.set_xticks([]); ax.set_yticks([])
plt.colorbar(sca, ax=ax, shrink=0.7, label="Signature score")

# (c) スコア分布(violin, 群別)
ax = axes[2]
order = ["normal_T_healthy", "nonmalignant_T_patient", "nonmalignant_T_SS", "malignant_SS"]
cols = ["#2980b9", "#8e44ad", "#f39c12", "#c0392b"]
data = [obs.loc[obs.malignancy == g, "sezary_score"].values for g in order]
parts = ax.violinplot(data, showmedians=True, widths=0.8)
for i, b in enumerate(parts['bodies']): b.set_facecolor(cols[i]); b.set_alpha(0.7)
ax.axhline(0.017, color="grey", ls="--", lw=0.8)
ax.text(0.5, 0.05, "malignancy threshold", fontsize=6, color="grey")
ax.set_xticks(range(1, 5)); ax.set_xticklabels(["Normal T\n(healthy)", "Non-malig T\n(patient)", "Non-malig T\n(SS)", "Malignant\nSézary"], fontsize=6)
ax.set_ylabel("Sézary signature score"); ax.set_title("Signature score by group")
fig.tight_layout()
fig.savefig("malignant_comparison.png", dpi=130, bbox_inches="tight")
plt.close(fig)
print(f"saved malignant_comparison.png")