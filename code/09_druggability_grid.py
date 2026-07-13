"""
Phase 6 — Open Targets tractability buckets
Per-target tractability bucket grid (UniProt-corrected localization).

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: e93c95e0-d592-46db-b760-bd6d7f0b1917
Declared inputs: [['ot_targets.json', '248bc04f-60fd-49c4-9a8a-120d9de818a0'], ['candidate_localization_druggability.csv', 'b925924a-f557-4519-bacd-262b9c9efc39']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import json, pandas as pd, numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import matplotlib.patches as mpatches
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
ot=json.load(open("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/c849eae0-3ae1-4c4a-b966-f310460c5937/v248bc04f_ot_targets.json"))
locdf=pd.read_csv("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/ed965831-7810-4e3e-8721-a6934b191288/vb925924a_candidate_localization_druggability.csv")
loc_map=dict(zip(locdf.gene, locdf.localization))
loc_en={"膜":"Membrane","細胞内":"Intracellular"}
mod_order=["SM","AB","PR"]
mod_label={"SM":"Small molecule","AB":"Antibody","PR":"PROTAC/degrader"}
mod_color={"SM":"#2c7fb8","AB":"#d95f0e","PR":"#31a354"}
buckets={m:[] for m in mod_order}
for t in ot["STAT3"]["tractability"]:
    if t["modality"] in buckets: buckets[t["modality"]].append(t["label"])
def true_counts(g): return sum(1 for t in ot[g]["tractability"] if t["modality"]=="SM" and t["value"])
intracell=sorted([g for g in ot if loc_map[g]=="細胞内"], key=true_counts, reverse=True)
genes=["IL2RB","TNFRSF1A"]+intracell
col_specs=[(m,b) for m in mod_order for b in buckets[m]]
def get_val(g,m,b):
    for t in ot[g]["tractability"]:
        if t["modality"]==m and t["label"]==b: return t["value"]
    return None
M=np.array([[1 if get_val(g,m,b) else 0 for (m,b) in col_specs] for g in genes])
ncol=len(col_specs); nrow=len(genes)
fig,ax=plt.subplots(figsize=(15,7))
for i,g in enumerate(genes):
    yy=nrow-1-i
    for j,(m,b) in enumerate(col_specs):
        c=mod_color[m] if M[i,j] else "#f0f0f0"
        ax.add_patch(Rectangle((j,yy),0.9,0.9,facecolor=c,edgecolor="white",lw=0.5))
boundaries=np.cumsum([len(buckets[m]) for m in mod_order]); start=0
for k,m in enumerate(mod_order):
    end=boundaries[k]
    ax.text((start+end)/2-0.05, nrow+0.5, mod_label[m], ha="center",va="bottom",fontsize=11,fontweight="bold",color=mod_color[m])
    if k>0: ax.axvline(start-0.05,color="black",lw=1.2)
    start=end
ax.set_xlim(-0.1,ncol); ax.set_ylim(-0.1,nrow+1.2)
ax.set_xticks([j+0.45 for j in range(ncol)])
ax.set_xticklabels([b for (m,b) in col_specs],rotation=45,ha="right",fontsize=8)
ax.set_yticks([nrow-1-i+0.45 for i in range(nrow)])
ax.set_yticklabels([f"{g}  ({loc_en[loc_map[g]]})" for g in genes],fontsize=9,fontstyle="italic")
ax.axhline(nrow-2-0.05,color="#d1495b",lw=1.5,ls="--",alpha=0.6)
for s in ["top","right","left","bottom"]: ax.spines[s].set_visible(False)
ax.tick_params(length=0)
handles=[mpatches.Patch(color=mod_color[m],label=f"{mod_label[m]} = True") for m in mod_order]
handles.append(mpatches.Patch(color="#f0f0f0",label="False / not assessed"))
ax.legend(handles=handles,loc="upper left",bbox_to_anchor=(1.005,1.0),fontsize=8,frameon=False)
ax.set_title("Open Targets tractability buckets: per-target True/False\n"
             "(colored = bucket assessed True; grey = False. Top 2 rows = membrane; below dashed line = intracellular)",fontsize=11,pad=28)
fig.tight_layout(); fig.savefig("tractability_buckets_grid.png",dpi=140,bbox_inches="tight"); plt.close(fig)
rows=[]
for g in genes:
    for (m,b) in col_specs:
        rows.append({"gene":g,"localization":loc_en[loc_map[g]],"modality":m,"bucket":b,"value":bool(get_val(g,m,b))})
pd.DataFrame(rows).to_csv("tractability_buckets_long.csv",index=False)
print("saved English grid + long CSV. rows:",len(rows))