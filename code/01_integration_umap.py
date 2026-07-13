"""
Phase 2 — Harmony integration UMAP
Batch-integrated UMAP (by dataset / disease / cluster).

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 9f2b4245-8c47-4f60-89af-37f0a0c2ad6e
Declared inputs: [['pbmc_umap.h5ad', '05b3f1df-4c63-4ff1-917b-a894c4d3531f']]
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
slim = sc.read_h5ad("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/4e0d569c-7e6f-444e-a770-a9e3a6c9f6fa/v05b3f1df_pbmc_umap.h5ad")
umap = slim.obsm["X_umap"]
obs = slim.obs

fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
ax = axes[0]
geos = sorted(obs.GEO.unique())
palette = plt.cm.tab10(np.linspace(0, 1, len(geos)))
for g, c in zip(geos, palette):
    m = (obs.GEO.values == g)
    ax.scatter(umap[m, 0], umap[m, 1], s=1.5, color=c, alpha=0.5, rasterized=True, label=g)
ax.set_title("By dataset (GEO)")
ax.set_xticks([])
ax.set_yticks([])
lg = ax.legend(markerscale=6, frameon=False, loc="upper right", fontsize=6)
for lh in lg.legend_handles:
    lh.set_alpha(1)

ax = axes[1]
dcol = {"SS": "#c0392b", "SS_patient_nonmalignant": "#e67e22", "healthy_donor": "#2980b9"}
for d, c in dcol.items():
    m = (obs.disease.values == d)
    ax.scatter(umap[m, 0], umap[m, 1], s=1.5, color=c, alpha=0.5, rasterized=True, label=d)
ax.set_title("By disease group")
ax.set_xticks([])
ax.set_yticks([])
lg = ax.legend(markerscale=6, frameon=False, loc="upper right", fontsize=6)
for lh in lg.legend_handles:
    lh.set_alpha(1)

ax = axes[2]
cl = sorted(obs.leiden.unique(), key=int)
cpal = np.vstack([plt.cm.tab20(np.linspace(0, 1, 20)), plt.cm.tab20b(np.linspace(0, 1, 20))])
for i, cid in enumerate(cl):
    m = (obs.leiden.values == cid)
    ax.scatter(umap[m, 0], umap[m, 1], s=1.5, color=cpal[i % 40], alpha=0.5, rasterized=True)
    cx, cy = np.median(umap[m, 0]), np.median(umap[m, 1])
    ax.text(cx, cy, cid, fontsize=6, fontweight="bold", ha="center", va="center")
ax.set_title(f"Leiden clusters (n={len(cl)})")
ax.set_xticks([])
ax.set_yticks([])

fig.tight_layout()
fig.savefig("umap_integration.png", dpi=130, bbox_inches="tight")
plt.close(fig)
print("saved umap_integration.png")