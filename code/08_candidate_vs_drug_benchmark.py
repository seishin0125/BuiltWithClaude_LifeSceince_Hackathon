"""
Phase 5 — benchmark vs approved-drug targets
Candidate KO reversal vs approved SS/CTCL drug-target KO.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: e12a7064-a32b-42db-90f7-2d3879a24b62
Declared inputs: [['drug_target_reversal.csv', '0684b4b0-946b-4fe2-a9d8-3c762727b5f4'], ['pct_reversal_by_gene.csv', 'ec911cac-4614-4829-bea9-c72bb51fb927']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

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


import numpy as np, pandas as pd, matplotlib.pyplot as plt
import matplotlib.patches as mpatches

apply_figure_style()

dg = pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/382ec1d7-4390-4d8b-a6c6-4be34d457492/v0684b4b0_drug_target_reversal.csv", index_col=0)
gr = pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/76efefb1-f687-4e32-96fc-eb2f083373ec/vec911cac_pct_reversal_by_gene.csv", index_col=0)
focus = ["STAT3","STAT5B","IL2RB","VAV1","MAPK1","NSD1","NSD2","EP300","PHF6","MBD3","DDX5","TNFRSF1A"]
cand = gr.reindex(focus)[["max"]].copy()

# 標的遺伝子 → 承認薬名
drug_name = {
 "RXRB":"Bexarotene","RXRA":"Bexarotene","RXRG":"Bexarotene",
 "HDAC1":"Vorinostat/Romidepsin","HDAC2":"Vorinostat/Romidepsin","HDAC3":"Vorinostat/Romidepsin","HDAC6":"Vorinostat/Romidepsin",
 "IL2RA":"Denileukin diftitox","TNFRSF8":"Brentuximab vedotin",
 "CCR4":"Mogamulizumab","CD52":"Alemtuzumab",
 "JAK2":"Ruxolitinib (trial)","IFNAR1":"Interferon-α","IFNAR2":"Interferon-α",
}
dep = dg[dg.mechanism.str.startswith("depletion")]
meas = dg[~dg.mechanism.str.startswith("depletion")]

fig, ax = plt.subplots(figsize=(12.5, 8))
rows = []
for g, r in cand.sort_values("max").iterrows(): rows.append((g, r["max"], "#c0392b", None))
rows.append((None, None, None, None))
for g, r in meas.sort_values("max").iterrows(): rows.append((g, r["max"], "#2c7fb8", drug_name.get(g, "")))
rows.append((None, None, None, None))
for g, r in dep.sort_values("max").iterrows(): rows.append((g, r["max"], "#95a5a6", drug_name.get(g, "")))

y = 0; yticks = []; ylabels = []
for g, v, c, drug in rows:
    if g is None: y += 0.6; continue
    ax.barh(y, v, color=c, edgecolor="black", lw=0.5, height=0.7)
    ax.text(v+0.08 if v >= 0 else v-0.08, y, f"{v:.1f}%", va="center",
            ha="left" if v >= 0 else "right", fontsize=7.5, fontweight="bold")
    if drug:
        ax.text(3.85, y, f"← {drug}", va="center", ha="left", fontsize=8, color=c, fontstyle="italic")
    yticks.append(y); ylabels.append(g); y += 1
ax.set_yticks(yticks); ax.set_yticklabels(ylabels, fontsize=9, fontstyle="italic")
bench = meas["max"].max()
ax.axvline(bench, color="#e67e22", lw=1.5, ls="--", zorder=1)
ax.text(bench, y-0.4, f"  approved-drug benchmark ({bench:.1f}%)", color="#b9770e", fontsize=8, va="top")
ax.axvline(0, color="black", lw=0.8)
ax.set_xlim(-1.2, 7.0)
ax.set_xlabel("Disease-axis reversal (%) — how far KO shifts CD4 T cells toward healthy (best condition)")
ax.set_title("Candidate KO genes vs targets of approved SS/CTCL drugs\n"
             "Drug name shown next to each drug-target gene; candidates match or exceed clinically-validated targets", fontsize=11)
handles = [mpatches.Patch(color="#c0392b", label="Candidate KO gene (this study)"),
           mpatches.Patch(color="#2c7fb8", label="Drug target — transcriptional reprogramming (measurable here)"),
           mpatches.Patch(color="#95a5a6", label="Drug target — cell-depletion mechanism (NOT captured by this assay)")]
ax.legend(handles=handles, loc="lower right", fontsize=8, frameon=True)
fig.tight_layout()
fig.savefig("candidate_vs_drug_targets.png", dpi=140, bbox_inches="tight")
plt.close(fig)
print("saved with drug names")