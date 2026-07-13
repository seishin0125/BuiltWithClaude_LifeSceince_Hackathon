# Sézary Syndrome: Therapeutic Target Discovery via Single-Cell Analysis
### Claude Science Hackathon — Research submission

> **Question:** Starting from a CD4⁺ T cell Perturb-seq dataset already on hand, can we identify the most impactful drug target?

Starting from an existing CD4⁺ T cell Perturb-seq dataset (genome-wide CRISPR KO × single-cell transcriptomics), we selected Sézary syndrome (SS, the leukemic variant of cutaneous T-cell lymphoma) as the disease best suited to leverage it, and integrated public single-cell data with functional genomics to search for therapeutic targets. **We identified IL2RB (CD122) as a leading target candidate**, and further evaluated it down to the level of an antibody-based degrader drug modality.

---

## Key Finding (discrete result)

**IL2RB (CD122) = Top-ranked therapeutic target candidate from Perturb-seq KO-reversal analysis**

1. **A target invisible to expression analysis.** The KO-reversal score and the gene's own degree of upregulation in SS are essentially uncorrelated (Spearman ρ = +0.055). It does not appear among the top hits of differential expression or enrichment analyses, and only emerges once functional perturbation (Perturb-seq) data is integrated.
2. **Effect size exceeding approved-drug targets.** When effect sizes for reverting the disease state toward the healthy direction are compared on the same axis against targets of currently approved SS/CTCL drugs, IL2RB (7.4% disease-axis reversion) is approximately double that of clinically validated targets (bexarotene's target RXR = 3.25%; HDAC inhibitor targets = 3.08%).
3. **A path toward T-cell-restricted therapy.** RNF149, a transmembrane E3 ligase that degrades IL2RB, shows restricted expression in blood/lymphoid tissue (8-fold tissue selectivity), suggesting that even systemic administration could confine the drug's action to the T-cell lineage.
4. **Competitive white space.** Among approved and pipeline CTCL/SS therapeutics, no drug targets IL2RB (β chain), and none uses a degrader modality.

---

## Contents of This Repository

| File | Contents |
|---|---|
| [`research_writeup.md`](research_writeup.md) | **Integrated report (Markdown, renders on GitHub with all 25 figures)** — covers the entire Phase 0–9 workflow; figures in [`images/`](images), data files linked from [`files/`](files) |
| [`research_writeup.html`](research_writeup.html) | Same report as a **self-contained HTML** (figures embedded) — readable by opening in a browser offline |
| [`slide_deck.html`](slide_deck.html) | **10-slide presentation deck** — self-contained; → / ← to navigate, `S` for speaker notes, `F` fullscreen |
| [`target_explorer.html`](target_explorer.html) | **Interactive target explorer** — displays KO-reversal, downstream impact, druggability, and degrader suitability for 136 genes (no server required) |
| [`code/`](code) | **Per-artifact producing code** (Phase 1–8) + [`requirements.txt`](code/requirements.txt) — extracted from lineage; see [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for scope and run order |
| [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | How to reproduce: data prerequisites, run order, pinned environment, key parameters, honest scope of the code |
| [`SUMMARY.md`](SUMMARY.md), [`DEMO_SCRIPT.md`](DEMO_SCRIPT.md), [`SLIDE_SCRIPT.md`](SLIDE_SCRIPT.md) | Written summary and demo/slide narration |
| [`files/`](files) | Data files referenced by the report (CSV/PDB/manifest) |
| [`images/`](images) | Figures embedded by [`research_writeup.md`](research_writeup.md) (25 PNGs) |

> **Note:** The final integrated AnnData object `pbmc_sezary_final.h5ad` (179,880 cells × 28,278 genes, 2.1 GB) is not included due to its size — see [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for how to regenerate or fetch it. The [`code/`](code) scripts are the faithful producing code of each artifact, not a single push-button pipeline (details in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)).

---

## Approach (Phase 0–9)

0. **Target disease selection** — SS was ranked Tier 1 using a four-layer evaluation framework (disease biology, druggability, connectivity to available data, and validity of a CD4-targeting strategy)
1. **Data collection** — Public SS scRNA-seq datasets were rigorously label-validated, narrowing to 5 datasets / 24 samples
2. **QC, integration, and annotation** — 179,880 cells integrated with Harmony (under a 7 GB RAM constraint)
3. **Malignant cell identification** — 63,127 malignant Sézary T cells defined via signature scoring, reproducing hallmarks such as CD7 loss
4. **Disease mechanism** — Described via a co-expression network along two axes: JAK-STAT hyperactivation plus AP-1/S100 gain, and loss of homeostatic/cytotoxic programs
5. **Target discovery** — Ranked healthy-reverting targets via Perturb-seq KO-reversal, validated as equal to or exceeding approved-drug targets
6. **Druggability, localization, and systemic expression** — Converged on IL2RB (β chain)
7. **Modality selection** — A degrader faithful to the KO evidence, with RNF149 identified as the optimal effector
8. **Structural analysis for degrader implementation** — Structural components identified (de novo design remained exploratory due to GPU constraints)
9. **Clinical value and competitive landscape** — Mechanistic differentiation and competitive white space within a rare disease

---

## How Claude Science Got Us There

Seven MCP connectors (GEO / Open Targets / UniProt / STRING / GTEx & HPA / PDB & AlphaFold / Antibody Registry) were run end-to-end together with scRNA-seq integration, structural analysis, and primary-source citation verification. Notable points:

- Completed integration of 179,880 cells with **7 GB RAM and no GPU** (per-sample QC, slim HVG selection, sparse-matrix PCA)
- Retrieved **only the necessary 2.8 GB log_fc layer via HTTP range requests** from a 16.8 GB Perturb-seq h5ad file
- Corrected a cross-database discrepancy (Open Targets' erroneous membrane localization for NSD1) **using UniProt as the primary source**
- Verified citations against original sources, distinguishing full-text confirmation (REULR) from abstract-only confirmation (PROTAB)

See the appendix "Claude Science Features Used in This Project" in [`research_writeup.md`](research_writeup.md) for details.

---

## Reproducibility and Limitations

This report represents a computational therapeutic target search based on public data and literature, intended to generate a therapeutic hypothesis. Clinical application would require experimental validation. Key limitations: only 2 healthy donor control samples were available; the reversal analysis relies on indirect inference from perturbations in healthy CD4 T cells; there is no direct experimental evidence of IL2RB degradation by a degrader; de novo binder design was not performed due to GPU constraints. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for full detail.

---

