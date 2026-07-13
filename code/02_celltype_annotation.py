"""
Phase 2 — cell-type annotated UMAP
Marker-scored Leiden cluster annotation.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 7b68e03d-b61f-44f3-bc6c-a981887b42cb
Declared inputs: [['pbmc_annotated.h5ad', 'b28dd2c7-11fb-4547-84da-ac46d84c3434']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import scanpy as sc
import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings("ignore")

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
cts = obs.cell_type.cat.categories.tolist()
cmap = np.vstack([plt.cm.tab20(np.linspace(0, 1, 20)), plt.cm.tab20b(np.linspace(0, 1, 20))])
n_leiden = obs.leiden.nunique()

fig, ax = plt.subplots(figsize=(11, 8))
for i, ct in enumerate(cts):
    m = (obs.cell_type.values == ct)
    ax.scatter(umap[m, 0], umap[m, 1], s=1.5, color=cmap[i], alpha=0.5, rasterized=True)
    cx, cy = np.median(umap[m, 0]), np.median(umap[m, 1])
    ax.text(cx, cy, ct, fontsize=6, fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.6))
ax.set_title(f"PBMC cell-type annotation ({obs.shape[0]:,} cells, {len(cts)} cell-type labels from {n_leiden} Leiden clusters)")
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("UMAP1"); ax.set_ylabel("UMAP2")
fig.tight_layout()
fig.savefig("umap_celltypes.png", dpi=130, bbox_inches="tight")
plt.close(fig)
print("fixed umap_celltypes.png caption")