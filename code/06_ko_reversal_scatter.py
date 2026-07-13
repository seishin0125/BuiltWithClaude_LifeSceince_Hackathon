"""
Phase 5 — Perturb-seq KO reversal
KO reversal score scatter (disease-signature anti-correlation).

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: d0f58084-f8a6-4535-80dd-720e7e470805
Declared inputs: [['cd4_network_nodes.csv', '43d706d7-643e-4d14-97f1-ca6f38337235'], ['reversal_combined_ranking.csv', 'd0a18307-5557-4bff-b9d9-b0472e0b330e']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

def apply_figure_style():
    mpl.rcParams.update({
        'font.size': 10,
        'axes.labelsize': 10,
        'axes.titlesize': 11,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
        'figure.dpi': 100,
        'axes.spines.top': False,
        'axes.spines.right': False,
    })

apply_figure_style()

comb = pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/3f903e73-0d46-4240-b75b-9ca003eb8e78/vd0a18307_reversal_combined_ranking.csv", index_col=0)

focus = ["STAT3", "STAT5B", "VAV1", "IL2RB", "PHF6", "NSD1", "NSD2", "EP300", "MBD3", "MAPK1", "DDX5", "TNFRSF1A", "GANAB", "TMED10"]
focus = [g for g in focus if g in comb.index]

fig, ax = plt.subplots(figsize=(9, 7))
sc_all = ax.scatter(comb.rev_signature, comb.rev_network, s=14, c=comb.rev_bidirectional,
                    cmap="RdPu", alpha=0.6, edgecolors="none", rasterized=True, vmin=0, vmax=0.09)
for g in focus:
    r = comb.loc[g]
    ax.scatter(r.rev_signature, r.rev_network, s=45, facecolors="none", edgecolors="black", lw=1.1, zorder=5)
    ax.annotate(g, (r.rev_signature, r.rev_network), fontsize=7, fontweight="bold", fontstyle="italic",
                xytext=(4, 3), textcoords="offset points", zorder=6)
ax.set_xlabel("Signature reversal score (all DE genes)")
ax.set_ylabel("Network-hub reversal score (malignancy network)")
ax.set_title("CD4+ T cell KO screen: reversal of Sézary disease signature\n(each point = one KO gene, ≥2 conditions)")
plt.colorbar(sc_all, ax=ax, shrink=0.7, label="Bidirectional normalization")
fig.tight_layout()
fig.savefig("ko_reversal_scatter.png", dpi=140, bbox_inches="tight")
plt.close(fig)
print("saved ko_reversal_scatter.png")