"""
Phase 8 — RNF149 domain map
AlphaFold domain architecture + pLDDT profile.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 762fe163-415f-4a03-ba0f-b7c41cb4b212
Declared inputs: (in-memory state from prior pipeline steps)
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import matplotlib.pyplot as plt
import numpy as np

# Parse RNF149 AF pdb to get CA b-factor (pLDDT)
ca_res = []
ca_bf = []

# Read the PDB file directly
pdb_lines = open("struct/RNF149_AF.pdb").readlines()
for line in pdb_lines:
    if line.startswith("ATOM") and line[12:16].strip() == "CA":
        ca_res.append(int(line[22:26]))
        ca_bf.append(float(line[60:66]))

ca_res = np.array(ca_res)
ca_bf = np.array(ca_bf)

plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

fig, axes = plt.subplots(2, 1, figsize=(13, 7.5), gridspec_kw={"height_ratios": [1, 2.2]})

# --- Panel A: domain map ---
ax = axes[0]
domains = [("Signal\npeptide", 1, 32, "#95a5a6"),
           ("Extracellular PA domain\n(degrader-targetable)", 33, 200, "#27ae60"),
           ("TM", 201, 219, "#e67e22"),
           ("Juxta-\nmembrane", 220, 268, "#bdc3c7"),
           ("Cytoplasmic\nRING (E3 catalytic)", 269, 320, "#8e44ad"),
           ("Disordered tail", 321, 400, "#d8d8d8")]
for name, s, e, c in domains:
    ax.barh(0, e - s, left=s, height=0.5, color=c, edgecolor="black", lw=0.8)
    ax.text((s + e) / 2, 0, name, ha="center", va="center", fontsize=8,
            color="white" if c in ["#27ae60", "#8e44ad", "#e67e22"] else "black", fontweight="bold")
ax.set_xlim(0, 400)
ax.set_ylim(-0.5, 0.5)
ax.set_yticks([])
ax.set_xlabel("RNF149 residue (UniProt Q8NC42, 400 aa)")
ax.set_title("A. RNF149 domain architecture (PA–TM–RING type transmembrane E3 ligase)\nDegrader must engage the extracellular PA domain (aa 33–200) — the RING catalytic domain is cytoplasmic",
             fontsize=10, loc="left")

# --- Panel B: pLDDT profile ---
ax2 = axes[1]
ca_res_l = ca_res
ca_bf_l = ca_bf
ax2.fill_between(ca_res_l, ca_bf_l, color="#3498db", alpha=0.25)
ax2.plot(ca_res_l, ca_bf_l, color="#2471a3", lw=1.2)
# domain backgrounds
for name, s, e, c in domains:
    ax2.axvspan(s, e, color=c, alpha=0.10)
ax2.axhline(90, ls=":", color="#27ae60", lw=1)
ax2.text(402, 90, "very high (90)", fontsize=7, color="#27ae60", va="center")
ax2.axhline(70, ls=":", color="#e67e22", lw=1)
ax2.text(402, 70, "confident (70)", fontsize=7, color="#e67e22", va="center")
# highlight PA domain
ax2.axvspan(33, 200, ymin=0, ymax=1, fill=False, edgecolor="#27ae60", lw=2.2)
ax2.set_xlim(0, 400)
ax2.set_ylim(0, 100)
ax2.set_xlabel("RNF149 residue")
ax2.set_ylabel("AlphaFold pLDDT")
ax2.set_title("B. Per-residue model confidence — PA domain (aa 33–200) is high-confidence (mean pLDDT 90), a usable design target;\nRING/tail confidence lower. No experimental RNF149 structure exists; this is the AlphaFold DB model (v6).",
              fontsize=9.5, loc="left")
fig.tight_layout()
fig.savefig("rnf149_domain_map.png", dpi=145, bbox_inches="tight")
plt.close(fig)
print("saved rnf149_domain_map.png")