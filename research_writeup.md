# Sézary Syndrome Single-Cell Analysis for Therapeutic Target Discovery — Integrated Report


*With the aim of exploring high-impact drug discovery targets, Sézary syndrome was selected as the target disease — a record of the full analysis, from dataset collection to drug discovery modality selection*

---

## Executive Summary

<!-- [EX-1] -->
This analysis aims to **identify high-impact drug discovery targets from single-cell data and functional genomics**, selecting Sézary syndrome (SS) as the target disease. We collected and integrated publicly available SS scRNA-seq datasets to identify malignant T cells, and searched for targets that "push back" their aberrant gene expression state "toward the healthy direction" by cross-referencing against genome-wide Perturb-seq (CRISPR KO) data. Ultimately, **IL2RB (CD122)** was identified as a promising target, and we further evaluated its druggability, subcellular localization, systemic expression, and even the drug discovery modality (antibody-based degradation induction = degrader) and the selectivity of its degradation machinery.

<!-- [EX-1b] -->
**Significance of this analysis (three novel aspects):**

<!-- [EX-1c] -->
1. **Captured a target invisible to expression analysis alone.** The KO reversal score and the gene's own degree of expression upregulation in SS are nearly uncorrelated (Spearman ρ=+0.055), meaning that leading targets do not appear at the top of differential expression or enrichment analyses. This is a class of targets that emerges only when integrated with functional perturbation (Perturb-seq) (a non-oncogene addiction–like mechanism).
2. **Effect size exceeding that of already-approved drug targets.** When the effect size of pushing the disease state toward the healthy direction is compared on the same axis against the targets of already-approved SS/CTCL drugs, the candidate group surpasses clinically validated targets (bexarotene target RXR = 3.25%, HDAC inhibitor targets = 3.08%), with the top candidate IL2RB reaching approximately twice that level (7.4%).
3. **A therapeutic path that can be narrowed to T cells.** From the systemic expression profile of the transmembrane E3 ligases that degrade IL2RB, we show that RNF149 is confined to the blood/lymphoid system (8-fold tissue selectivity) while being highly expressed in the target cells, suggesting the possibility of confining the site of action to the T-cell lineage even with systemic administration.

<!-- [EX-2] -->
**Key conclusions:**

<!-- [EX-3] -->
1. Five datasets and 24 samples were integrated to construct an analysis-ready AnnData object of **179,880 cells**. Of these, **63,127 cells** were identified as malignant Sézary T cells.
2. In malignant CD4 T cells, **enhancement of the JAK-STAT axis (STAT3/STAT5B), loss of CD7 (a hallmark of SS diagnosis), elevation of AP-1/S100 family genes, and loss of homeostatic and cytotoxic programs** co-occur.
3. KO reversal analysis derived from Perturb-seq identified **IL2RB, STAT5B, STAT3, MAPK1, NSD1, and DDX5**, among others, as top-ranked KO targets for pushing the disease state toward the healthy direction. These reversal effects are **equal to or greater than those of the targets of already-approved SS/CTCL drugs (bexarotene, HDAC inhibitors)**.
4. The top intracellular targets have poor druggable pockets, making small-molecule development difficult. In contrast, **IL2RB has the highest reversal score and is membrane-localized**, making **antibody-based degraders (LYTAC/AbTAC/PROTAB systems)** a promising drug discovery route.
5. Among the transmembrane E3 ligases required for degraders, **RNF149** is the most practical device, being highly expressed in the target cells (42% of malignant SS T cells) while being confined systemically to the blood/lymphoid system (8-fold tissue selectivity).

<!-- [EX-4] -->
> **Note:** This report is a computational target discovery exercise based on public data and literature, intended to generate therapeutic hypotheses. Clinical application requires experimental validation, and clinical decisions should be made by the attending physician based on individual patient information.

---

## Phase 0 — Target disease selection originating from Perturb-seq

<!-- [P0-1] -->
The true starting point of this project was not a "specific disease" but the objective of "**identifying the most impactful drug discovery target from the Perturb-seq data available on hand for CD4⁺ T cells**." Accordingly, the first task was the **selection of a target disease** itself, one that would allow this functional genomics asset to be leveraged to its fullest. This target disease exploration was carried out prior to the present analysis session, and its conclusion was the selection of Sézary syndrome (SS). The following is a summary of the selection logic (for details, see the shared document [CD4_Perturbseq_target_selection_JA.md](files/CD4_Perturbseq_target_selection_JA.md)).

<!-- [P0-2] -->
### 0.1 Available assets and the aim of the exploration

<!-- [P0-3] -->
- **Available data:** **Perturb-seq** (gene perturbation × single-cell transcriptome) of human CD4⁺ T cells derived from PBMCs
- **Aim:** To search for a disease that could be treated by targeting CD4⁺ T cells themselves, or the gene networks controlled by CD4, and to connect the available Perturb-seq data to that disease in order to derive a target
- **Assumed workflow:** Identify pathological CD4 subsets and upregulated gene networks via clinical scRNA-seq → for antibody targets, use surface molecules + HPA organ specificity; for small-molecule/degrader targets, evaluate network suppression capability via Perturb-seq

<!-- [P0-4] -->
### 0.2 Selection criteria built up in four layers

<!-- [P0-5] -->
Disease selection was not decided in a single step; rather, evaluation axes were progressively added to narrow down the candidates. This is the core of the selection logic.

<!-- [P0-6] -->
1. **Layer 1 (basic disease biology):** Existence of human data with high clinical predictivity, involvement of CD4⁺ T cells in pathology, therapeutic importance of CD4 targeting, causal evidence from CD4 depletion/transfer
2. **Layer 2 (conditions as a drug discovery target):** Human genetic support (GWAS/eQTL), target druggability and expression specificity (restriction to the pathogenic subset = safety margin), separability of pathogenic CD4, unmet need, differentiation, and translatability
3. **Layer 3 (practical constraints of the available data):** Since the Perturb-seq data are derived from **blood CD4**, the pathogenic program must (a) be observable in blood and (b) be cell-intrinsic and reproducible in circulating CD4/in vitro. → Diseases in which tissue-resident CD4 plays the leading role (IBD, islet-type T1D, etc.) connect poorly to Perturb-seq and are thus disadvantaged
4. **Layer 4 (validity of the strategy of targeting CD4):** Whether CD4 is a non-redundant, rate-limiting driver, human clinical track record of T-cell-targeting drugs, whether restriction to the pathogenic subset avoids pan-immunosuppression, and added value on top of existing cytokine/receptor-targeted drugs

<!-- [P0-7] -->
### 0.3 Selection outcome and the emergence of Sézary syndrome

<!-- [P0-8] -->
In the integrated Tier evaluation combining the four layers, **Sézary syndrome/CTCL and ATLL were positioned at Tier 1**. The essence of the selection philosophy lies in the following contrast — SLE, which is unmatched in the quality and quantity of data, dropped in ranking because Layer 4 (strategic validity of CD4 targeting) raised concerns about **autonomization of downstream effectors**, whereas SS, initially unfamiliar, rose to Tier 1 owing to the directness of the logic "**malignant CD4 = circulating effector in the blood = eliminating it constitutes treatment**" and the existence of already-approved surface targets (CCR4/KIR3DL2/CD30/CD52).

<!-- [P0-9] -->
Deciding factors in selecting Sézary syndrome for in-depth investigation:
- Because the pathogenic malignant CD4 cells themselves **circulate in peripheral blood**, the PBMC-based Perturb-seq analysis workflow can be applied almost as-is (this best satisfies Layer 3)
- **scRNA-seq of blood CD4 (with TCR information) has been made publicly available across multiple independent cohorts**, with inter-patient diversity and subset structure already reported
- Clinical targets such as CCR4/KIR3DL2/CD30/CD52 already exist, allowing the validity of the target exploration workflow to be verified while "checking against known answers"

<!-- [P0-10] -->
> **Connection to the present session:** Phases 1–9 that follow are built upon the foundation of "SS × blood CD4" established by this selection. The originally intended flow — collecting publicly available SS scRNA-seq data in Phase 1 (including GSE124899/GSE146586, etc., which were already confirmed at the time of selection) and connecting the available Perturb-seq data as a KO-reversal analysis in Phase 5 — is being executed exactly as planned. Note that the exploration in this Phase 0 was conducted separately in a preceding stage, and its primary record is in the shared document mentioned above.

## Phase 1 — Collection of Public Datasets and Scope Determination

### 1.1 Exploration and Annotation

<!-- [P1-1] -->
GEO and ArrayExpress were cross-searched to comprehensively collect single-cell datasets for Sézary syndrome/cutaneous T-cell lymphoma (CTCL). From 76 unique GEO series, supplementary files (matrix/contig/vdj/atac/adt/spatial) for each sample were examined across 29 single-cell candidates to determine the type — **scRNA-seq / scTCR-seq / scATAC-seq / CITE-seq / spatial transcriptomics** — and the presence of Sézary samples was annotated on a five-level scale: Yes/Likely/Partial/No.

<!-- [P1-2] -->
Dataset annotation table (29 single-cell candidates, type × Sézary presence): [sezary_ctcl_singlecell_datasets.csv](files/sezary_ctcl_singlecell_datasets.csv)

### 1.2 Stepwise Narrowing

<!-- [P1-3] -->
Following the user's instructions, the analysis scope was determined through a stepwise process:

<!-- [P1-4] -->
1. **Disease filter** — Only datasets containing Sézary samples were retained, with healthy-subject data from within the same dataset adopted as controls. Data associated with other diseases were excluded.
2. **Modality** — First restricted to scRNA-seq (data with expression matrices) → 7 datasets. Of these, GSE124899 is a super-series encompassing GSE122703/GSE124898 and was treated as the representative entry, giving effectively 5 unique datasets.
3. **Tissue** — Split into a PBMC/blood group and a skin group. This report covers the **PBMC/blood group**.

### 1.3 Verification of Sample Composition (Including an Important Correction)

<!-- [P1-5] -->
In the process of verifying the disease label for each individual sample, several distinctions missed by the initial automated classification were corrected. Of particular importance:

<!-- [P1-6] -->
- **All 4 samples of GSE124899 originate from a single SS patient (Patient1)**, and among them the 'Nonmalignant' label did not refer to an independent healthy donor but rather to the **non-malignant T-cell fraction of the same patient**. This was distinguished from healthy donors as `SS_patient_nonmalignant`.
- The correct count for the SS expression (GEX) samples of GSE207679 is **4 samples**, once the portion mistakenly counted as TCR data is excluded.

<!-- [P1-7] -->
**Finalized PBMC group = 24 GSM**:

<!-- [P1-8] -->
| Disease category | Number of samples | Description |
|---|---|---|
| SS (malignant) | 20 | Peripheral blood/PBMC of Sézary syndrome patients |
| SS_patient_nonmalignant | 2 | Non-malignant T-cell fraction from SS patients (same patient) |
| healthy_donor | 2 | Independent healthy donors |

<!-- [P1-9] -->
> **Important analytical limitation:** There are only **2 samples** of truly independent healthy donor controls. Comparisons between SS and healthy subjects are always accompanied by statistical limitations stemming from this small control count. Subsequent conclusions must be interpreted with this premise in mind.

<!-- [P1-10] -->
Sample manifest: [sezary_scRNAseq_sample_manifest.csv](files/sezary_scRNAseq_sample_manifest.csv) / [sezary_PBMC_group.csv](files/sezary_PBMC_group.csv)

## Phase 2 — QC, Batch Integration, and Cell Type Annotation

### 2.1 Quality Control and Doublet Removal

<!-- [P2-1] -->
24 samples were individually loaded (3 formats: 10x mtx / 10x h5 / dense TSV) and integrated via an outer join on the gene union (an inner join on shared genes only would omit key markers such as CD8A/MS4A1/LYZ). QC filters (detected genes ≥200, total UMI ≥500, mitochondrial fraction <15%) and doublet removal with scrublet were applied, yielding **191,364 → 179,880 cells** (28,278 genes).

<!-- [P2-2] -->
![QC metrics](images/qc_metrics.png)

<!-- [P2-3] -->
Per-sample QC summary: [qc_summary.csv](files/qc_summary.csv)

### 2.2 Normalization, Dimensionality Reduction, and Batch Integration

<!-- [P2-4] -->
After log normalization, principal component analysis was performed on 2,000 HVGs (30 PCs retained). Batch integration was performed with **Harmony**, using dataset (GEO) as the batch variable. Under compute resource constraints (7GB memory), the entire pipeline was completed in-memory using sparse-matrix PCA that omitted the scaling step, together with a slim-object strategy.

<!-- [P2-5] -->
![PCA variance explained](images/pca_variance.png)

<!-- [P2-6] -->
Leiden clustering (resolution 1.0) yielded 32 clusters. In the post-integration UMAP, the central T cell population was well integrated, while residual structure attributable to differences in sorting strategy (GSE207679 = CD4+ sorted, GSE146586 = CD45+ immune cells) was also observed.

<!-- [P2-7] -->
![Harmony-integrated UMAP](images/umap_integration.png)

### 2.3 Cell Type Annotation

<!-- [P2-8] -->
Based on a marker set for 13 cell types, the 32 Leiden clusters were manually annotated into 20 cell type labels. **The CD4 T lineage accounted for 73% of the total (131,270 cells)**, reflecting a composition in which SS patient peripheral blood is strongly skewed toward malignant CD4 T cells. Two clusters with high KIR3DL2/TOX/GATA3 expression emerged as malignant candidates, and these also showed skewed usage of TCR V genes (clonality).

<!-- [P2-9] -->
![Cell type UMAP](images/umap_celltypes.png)

<!-- [P2-10] -->
![Marker dot plot](images/marker_dotplot.png)

<!-- [P2-11] -->
Cell type marker table: [celltype_markers.csv](files/celltype_markers.csv)

---

## Phase 3 — Identification of Malignant Sézary T Cells and SS vs. Healthy Donor Comparison

### 3.1 Identification via Malignant Signature

<!-- [P3-1] -->
The seven Sézary malignancy-positive marker genes (KIR3DL2/TOX/GATA3/DNM3/PLS3/TWIST1/EPHA4) were z-scored and averaged to compute a malignant signature score for all cells. Score distributions by disease status were clearly separated (healthy CD4 T mean −0.30 / SS-derived +0.17).

<!-- [P3-2] -->
**Malignancy determination rule** (AND of 3 conditions): `CD4 T cell` ∧ `signature score > 0.017` (95th percentile of healthy CD4 T) ∧ `SS-derived`. By this criterion, **63,127 cells were identified as malignant Sézary T cells**, detected across all 5 datasets.

<!-- [P3-3] -->
![Comparison of malignant vs. normal T cells](images/malignant_comparison.png)

### 3.2 Differential Expression Analysis (Malignant vs. Healthy)

<!-- [P3-4] -->
Wilcoxon testing of malignant Sézary T cells vs. healthy donor T cells yielded 1,201 upregulated genes and 699 downregulated genes. **KIR3DL2/TOX/GATA3/PLS3/DNM3/TWIST1 were upregulated, while CD7 was downregulated**, a pattern consistent with the established molecular picture of Sézary syndrome (loss of CD7 is a hallmark of SS diagnosis).

<!-- [P3-5] -->
![Volcano plot](images/volcano_malignant.png)

<!-- [P3-6] -->
Full gene DE results: [malignant_vs_healthy_DE.csv](files/malignant_vs_healthy_DE.csv) / Malignant fraction by sample: [sample_summary.csv](files/sample_summary.csv)

<!-- [P3-7] -->
The proportion of malignant cells varied widely across samples, from 3% to 96%, reflecting inter-patient differences in disease burden. In healthy donors and the non-malignant fraction of patients, the malignancy determination rate was nearly 0%, corroborating the discriminative power of the signature (however, since the determination rule includes a disease-origin condition, this is not a definitional tautology by construction; rather, the basis for its discriminative power lies in **the separation of the score distribution itself prior to disease filtering**—healthy 5% / non-malignant 3% / SS 54% exceeding the threshold).

## Phase 4 — Gene Co-expression Network of CD4 T Cells

<!-- [P4-1] -->
We constructed a gene network explaining differences in disease state between CD4 T cells from the patient group and the healthy group (for group balance, patient SS was downsampled to 15,000 cells + all 6,232 healthy cells + all 7,708 non-malignant cells = 28,940 cells). The top 150 biological DE genes, with technical genes excluded, were used as nodes, integrating co-expression (Spearman) in the patient group with STRING PPI.

<!-- [P4-2] -->
In the patient group, coordination among genes was higher than in the healthy group (mean |correlation| 0.091 vs 0.073), with expression programs more strongly coupled under the disease state. Greedy modularity detected four functional modules:

<!-- [P4-3] -->
| Module | Number of genes | Direction in patients | Biological meaning | Representative hubs |
|---|---|---|---|---|
| **M0** | 41 | Up | AP-1 / immediate early response | JUN, FOS, JUNB, KLF2, ITGB1 |
| **M1** | 41 | Up | S100 / adhesion & invasion | CD52, S100A10, EMP3, TSC22D3 |
| **M2** | 34 | Down | T cell homeostasis & mitochondria | CD7, GIMAP5, TOMM6, TGFBR2 |
| **M3** | 11 | Down | T cell adhesion & cytotoxicity | CD2, CD48, GZMM, TRBC1 |

<!-- [P4-4] -->
![CD4 Gene Network](images/cd4_gene_network.png)

<!-- [P4-5] -->
![Comparison of Module Activity Between Groups](images/cd4_module_activity.png)

<!-- [P4-6] -->
A **two-axis disease picture** emerged: malignant CD4 T cells **(gain) acquire an AP-1 transcription factor + S100-family invasion program**, while **(loss) losing the homeostasis and cytotoxicity programs of normal T cells**. AP-1 (JUN/FOS) is known as a major oncogenic transcription factor in CTCL, and it formed the largest hub in the network as well. The decrease in CD7 was again reproduced here as a hallmark.

<!-- [P4-7] -->
*(Note: the AP-1/immediate early response module M0 is susceptible to culture and sample-processing effects, and there are cases—such as the patient non-malignant fraction taking values outside the range at the module-average level—where the direction of individual genes does not match the module average.)*

<!-- [P4-8] -->
Hub genes: [cd4_network_hubs.csv](files/cd4_network_hubs.csv) / Module activity: [module_activity_by_group.csv](files/module_activity_by_group.csv)

---

## Phase 5 — Target Discovery via Perturb-seq KO Reversal Analysis

### 5.1 Methods

<!-- [P5-1] -->
We referenced a genome-wide Perturb-seq dataset for CD4+ T cells (provided by the hackathon organizers; Zhu, Dann et al., bioRxiv 2025; GitHub `emdann/GWT_perturbseq_analysis_2025`) and analyzed **which gene KOs revert the SS disease state toward the healthy side**. From the 16.8 GB DE statistics h5ad file, only the required log_fc layer (2.8 GB) was retrieved via range requests.

<!-- [P5-2] -->
**Reversal score** = the sign-reversal of the weighted cosine similarity between the disease signature vector (logFC of patient SS vs. healthy) and the KO effect vector. A positive score indicates that the KO effect is opposite to the disease direction (i.e., normalizing). This follows a connectivity-map-type approach. 7,822 perturbations that passed the confidence filters (on-target KD significance & target cells ≥50 & trans-effect genes ≥5) were evaluated.

### 5.2 Top Candidate Targets

<!-- [P5-3] -->
An integrated ranking was constructed by averaging the percentiles across three independent criteria (whole-signature reversal, bidirectional normalization, and malignant-network reversal), and 12 biologically noteworthy genes were finalized:

<!-- [P5-4] -->
- **JAK-STAT / TCR signaling axis**: STAT3, STAT5B, IL2RB, VAV1, MAPK1
- **Epigenome / chromatin axis**: NSD1, NSD2, EP300, PHF6, MBD3
- **Others**: DDX5, TNFRSF1A

<!-- [P5-5] -->
![KO reversal score scatter plot](images/ko_reversal_scatter.png)

<!-- [P5-6] -->
![KO reversal heatmap](images/ko_reversal_heatmap.png)

<!-- [P5-7] -->
Integrated ranking: [reversal_combined_ranking.csv](files/reversal_combined_ranking.csv)

### 5.3 How to Interpret the Magnitude of the Reversal Effect

<!-- [P5-8] -->
To intuitively illustrate the reversal effect, we calculated **the percentage by which each KO shifts the sample back toward the healthy direction on the disease axis (healthy 0% ⇔ SS 100%)**. The median reversion rate for a single KO was +0.3%, with even the maximum reaching only about 7% (IL2RB = 7.4%). This is a natural consequence of SS being multifactorial, and a single gene leaves most of the disease state intact. **What matters is not the absolute value but the rank order.**

<!-- [P5-9] -->
![Disease-axis reversion rate](images/pct_reversal_axis.png)

### 5.4 Benchmarking Against Approved Drug Targets

<!-- [P5-10] -->
To judge whether "a few percent" is substantial, we measured the KO of gene targets of already-approved SS/CTCL therapeutics on the same disease axis as a positive control.

<!-- [P5-11] -->
![Candidates vs. approved drug targets](images/candidate_vs_drug_targets.png)

<!-- [P5-12] -->
Among approved drug targets with a **measurable** transcriptional reprogramming mechanism, the highest value was **RXR, the target of bexarotene (3.25%)**, followed by the HDAC inhibitor target (HDAC3 = 3.08%). Many of the candidate genes (STAT3, STAT5B, IL2RB, VAV1, MAPK1, NSD1, PHF6, DDX5, TNFRSF1A) **exceeded this clinically validated benchmark**. In other words, the "few percent" seen for the candidate genes carries a significance equal to or greater than that of targets of drugs actually effective against SS.

<!-- [P5-13] -->
**Difference in evaluation axis depending on mechanism (important):** Mogamulizumab (anti-CCR4), alemtuzumab (anti-CD52), denileukin diftitox (anti-CD25/IL2RA), and brentuximab (anti-CD30) are **cell-depleting** agents that kill and eliminate malignant cells. Since KO of their targets does not normalize transcription, the reversion rate is nearly 0% in this transcription-based analysis; however, this does not negate the drugs' efficacy but rather reflects **a difference in evaluation axis** (shown in gray in the figure as "not applicable for measurement").

<!-- [P5-14] -->
Detailed reversion rates for drug targets: [drug_target_reversal.csv](files/drug_target_reversal.csv)

### 5.5 Relationship Between Reversal Effect and Self-Expression

<!-- [P5-15] -->
As a counterintuitive but important finding, **the KO reversal score showed essentially no correlation with the gene's own degree of expression upregulation in SS** (Spearman ρ = +0.055). It is not the case that "KO of a gene highly expressed in SS leads to reversal"; rather, KO exerts its effect through influence on downstream networks (a mechanism reminiscent of non-oncogene addiction). While genes such as TNFRSF1A, PHF6, and NSD1 are not highly expressed in SS yet their KO is effective, there are also genes (STAT3, STAT5B, IL2RB, DDX5) that are both highly expressed and whose KO is effective.

<!-- [P5-16] -->
![Reversal score vs. self-expression](images/reversal_vs_self_expression.png)

---

## Phase 6 — Druggability, Subcellular Localization, and Systemic Tissue Expression

### 6.1 Tractability (Open Targets)

<!-- [P6-1] -->
The druggability of the 12 candidate genes was evaluated using Open Targets. Open Targets does not provide a single druggability score but rather **groups of Boolean-type buckets by modality** (small molecule SM 8 buckets / antibody AB 9 / PROTAC etc. PR 8 / other OC 3). Whether each target was True/False in each bucket was visualized.

<!-- [P6-2] -->
![Tractability bucket grid](images/tractability_buckets_grid.png)

<!-- [P6-3] -->
- **Small molecule (SM)**: MAPK1 had the most True results among pocket-related buckets. EP300 has both pocket and ligand. STAT3 and others are True only for ligand-related buckets and lack druggable pockets.
- **Antibody (AB)**: Only the two membrane-localized genes (IL2RB, TNFRSF1A) were True for Clinical/localization buckets.
- **PROTAC/degrader (PR)**: Broadly True for nuclear factors (even when small-molecule approaches are difficult for nuclear chromatin factors, the degrader pathway remains viable).

### 6.2 Subcellular Localization

<!-- [P6-4] -->
Localization was determined using UniProt as the primary source (Open Targets' `isInMembrane` was erroneous for NSD1 = a nuclear protein, which was corrected by prioritizing UniProt). **Only IL2RB and TNFRSF1A are transmembrane** (single-pass type I). The other 10 genes are intracellular (nuclear: NSD1/NSD2/EP300/PHF6/MBD3/DDX5; cytoplasm⇄nucleus shuttling: STAT3/STAT5B; cytoplasmic: VAV1/MAPK1).

<!-- [P6-5] -->
![Localization and druggability](images/candidate_druggability.png)

<!-- [P6-6] -->
Localization/druggability details: [candidate_localization_druggability.csv](files/candidate_localization_druggability.csv)

### 6.3 Systemic Tissue Expression (GTEx / HPA)

<!-- [P6-7] -->
To estimate off-target toxicity, expression across 54 systemic tissues (GTEx) and tissue/immune cell specificity (HPA) was examined. Most genes show broad, housekeeping-type expression, but **IL2RB is restricted to immune tissues** (enriched in spleen and whole blood, nTPM=184 in NK cells), **VAV1** is also enriched in bone marrow/lymphoid tissue, and **TNFRSF1A** is enriched in immune cells (high in neutrophils).

<!-- [P6-8] -->
![GTEx systemic expression heatmap](images/gtex_tissue_heatmap.png)

<!-- [P6-9] -->
![HPA specificity table](images/hpa_specificity_table.png)

<!-- [P6-10] -->
Furthermore, **expression in SS/healthy T cells** obtained from prior analyses was arranged on the left side and contrasted with systemic expression. **STAT3 (healthy 0.38 → malignant 0.79) and STAT5B (0.13 → 0.27) show a clear increase in malignancy as the JAK-STAT axis**, while most other candidates show no large difference between malignant and healthy states.

<!-- [P6-11] -->
![Integrated diagram of T cell expression + systemic expression](images/expression_Tcell_plus_gtex.png)

---

## Phase 7 — Convergence on IL2RB and Selection of Drug Discovery Modality

### 7.1 Why IL2RB

<!-- [P7-1] -->
The logic of target selection converged as follows:

<!-- [P7-2] -->
- Upstream intracellular targets (STAT3, etc.) **lack a druggable pocket, making small-molecule approaches difficult**.
- **IL2RB shows a markedly high reversal score (7.4%, the highest class among all KOs) and is membrane-localized**, making it accessible to antibodies.
- Since Perturb-seq (CRISPR KO) is data that measures loss-of-function, the modality in which this evidence is most faithfully leveraged is one that **removes/stops the target = small-molecule inhibition and degradation induction (degrader)**. Because KO eliminates the protein entirely, it is mechanistically the pharmacological equivalent of a degrader.

### 7.2 Comparison with IL2RA (CD25) — α chain vs β chain

<!-- [P7-3] -->
IL2RB (CD122, β chain) and IL2RA (CD25, α chain) were compared along the same disease axis. The two differ in their roles as receptor subunits, and this difference was directly reflected in the perturbation effects.

<!-- [P7-4] -->
| Metric | IL2RA (CD25, α chain) | IL2RB (CD122, β chain) |
|---|---|---|
| Disease-axis reversal rate (best condition) | 2.74% | **7.40%** |
| Number of downstream DE genes | 9–24 | **227–1069** |
| Sum of normalization contribution | 155.8 | **420.3** |

<!-- [P7-5] -->
![IL2RA vs IL2RB](images/il2ra_vs_il2rb.png)

<!-- [P7-6] -->
**IL2RA (α chain) serves an affinity-modulating role** and does not transmit the signal itself, so its downstream impact is limited. **IL2RB (β chain) is the core transducer of JAK-STAT5 signaling** (shared by IL-2 and IL-15); its KO produces downstream changes that are orders of magnitude broader and substantially reverses the disease axis. This is consistent with its position of directly blocking the JAK-STAT axis that was found to be malignantly hyperactivated in Phase 4.

<!-- [P7-7] -->
Note that the IL-2 receptor that has historically been clinically targeted in SS/CTCL is the **α chain (CD25)** (e.g., denileukin diftitox), and these are cell-depleting agents (a point that is underestimated by transcriptional normalization metrics).

<!-- [P7-8] -->
Comparison summary: [il2ra_vs_il2rb_summary.csv](files/il2ra_vs_il2rb_summary.csv)

### 7.3 Antibody-based degrader modalities and degradation machinery

<!-- [P7-9] -->
When degrading IL2RB via an antibody-based approach, the modalities capable of degrading a membrane protein are **lysosome-based degraders** (LYTAC / AbTAC / PROTAB / KineTAC); AUTOTAC and classical PROTACs, which operate entirely on the cytoplasmic side, cannot target the extracellular domain. Which modality can be used is determined by **whether the corresponding degradation machinery (transmembrane E3 ligase, lysosomal transport receptor) is expressed in the target cell**.

<!-- [P7-10] -->
Since proteomic data from SS patient T cells are not publicly available (a PRIDE search returned 0 hits for Sézary, with CTCL-related entries limited to cell lines, drug-treated samples, and skin tissue), expression of the degradation machinery genes was evaluated using our own scRNA-seq data (63,127 malignant cells).

<!-- [P7-11] -->
![Expression of degradation machinery (malignant vs healthy T cells)](images/degrader_machinery.png)

<!-- [P7-12] -->
- **GalNAc-type LYTAC (ASGR1/2)** is essentially not expressed in T cells (liver-specific) → excluded.
- **KineTAC (ACKR3)** is also poorly expressed and disadvantageous.
- **M6P-type LYTAC (IGF2R)** is degradation-capable but shows comparable levels in malignant and healthy cells, with no selectivity.
- **AbTAC/PROTAB systems using transmembrane E3 ligases (RNF43/RNF149/RNF167)** are promising.

<!-- [P7-13] -->
Detailed expression of degradation machinery: [degrader_machinery_expression.csv](files/degrader_machinery_expression.csv)

### 7.4 Selectivity based on systemic tissue expression of E3 ligases / M6P receptor

<!-- [P7-14] -->
Whether the degrader machinery side could narrow down the systemic organs affected (i.e., selectivity on the machinery side) was evaluated using the systemic expression of RNF149, RNF167, and IGF2R (M6PR).

<!-- [P7-15] -->
![Systemic tissue expression of degradation machinery](images/degrader_machinery_tissue.png)

<!-- [P7-16] -->
| Machinery | Expression rate in target cells (malignant SS T) | Systemic tissue selectivity (max/median) | Degrader track record |
|---|---|---|---|
| **RNF149** | **42%** (highest) | **8.0-fold** (restricted to blood/lymph) | Claimed in PROTAB patent |
| RNF167 | 26.5% | 1.7-fold (uniform throughout body) | Receptor degradation demonstrated with REULR |
| RNF43 | 3.4% (low) | Somewhat broad | PROTAB (Nature 2022)/REULR |
| IGF2R (M6PR) | 8.9% | 3.4-fold | Demonstrated with LYTAC |

<!-- [P7-17] -->
**RNF149** possesses a **two-tiered selectivity** — high expression in the target cell (42%) combined with systemic restriction to blood/lymph (8-fold) — making it the most practical candidate degradation machinery. There is a trade-off in which RNF43 shows high cell selectivity between malignant and healthy cells (10-fold) but a low expression rate, while RNF167 has demonstrated degradation capability but shows uniform systemic expression with no selectivity.

<!-- [P7-18] -->
Tissue selectivity details: [degrader_machinery_tissue_selectivity.csv](files/degrader_machinery_tissue_selectivity.csv)

<!-- [P7-19] -->
> **Regarding the toxicity of anti-CD122 antibodies:** According to the literature, anti-CD122 antibody (Hu-Mikβ1) has been evaluated in clinical trials for T-LGL leukemia and HAM/TSP, and within the reported scope was not associated with significant toxicity (there are no administration cases in SS, and efficacy was limited). Given this point, and the fact that the "healthy T cells" in this analysis are derived from a separate donor rather than being normal T cells from within the body of the SS patient, the weak cell selectivity between malignant and normal cells need not be given excessive weight. The primary rationale for preferring degradation over neutralization lies in fidelity to the KO evidence and in the ability to mechanistically bypass the cis-presentation escape route observed with neutralizing antibodies.

## Phase 8 — Structural analysis toward degrader implementation (limited to exploration due to computational resource constraints)

<!-- [P8-1] -->
To bring the therapeutic hypothesis established in Phase 7 (an antibody-based degrader targeting IL2RB × RNF149) closer to implementation, we attempted a structural design of a bispecific tool antibody. We proceeded with a strategy of assembling the target-side (IL2RB) and E3-side (RNF149) arms by reusing existing structures as much as possible. **In conclusion, it became clear that a meaningful design would require a de novo binder design pipeline, which cannot be completed in a local CPU environment (7 GB RAM, no GPU). Below is a record of the structural facts established during this process, and the specific obstacles that blocked the design.**

<!-- [P8-2] -->
### 8.1 Identification of structural components

<!-- [P8-3] -->
- **IL2RB target side:** PDB **7S2S** (1.93 Å) provides an experimental structure of a camelid-derived nanobody (VHH; approximately 126 residues modeled in the structure, residue numbers 2–128) bound to the extracellular region of human IL2RB. We confirmed that the binding is dominated by CDR3 (residues 100–116), with 12 of the 13 interface residues concentrated in the CDR3 region — a typical nanobody binding mode. This can be directly reused as the target-side arm.
- **RNF149 (E3) side:** No experimental structure exists in the PDB. We used the AlphaFold DB predicted structure (Q8NC42, v6). The domain architecture is **extracellular PA domain (aa 33–200, mean pLDDT 90) / transmembrane helix (aa ~201–219) / cytoplasmic RING finger (aa 269 onward, the E3 catalytic domain)**. Since the degrader must grip the receptor from the extracellular side, the target is the high-confidence PA domain (figure below).
- **Precedent for RNF149 antibodies:** As far as publicly available, antibodies against RNF149 are limited to commercial detection reagents (for WB/IHC/ELISA use only); none with structural, variable-region sequence, or functional (neutralizing/degrading) information were found. **On the premise that no existing RNF149 antibody can be reused as a component for the design**, the RNF149-side arm requires de novo design.

<!-- [P8-4] -->
![RNF149 domain architecture and AlphaFold confidence](images/rnf149_domain_map.png)

<!-- [P8-5] -->
### 8.2 Validation and rejection of the "target substitution" approach

<!-- [P8-6] -->
For RNF149, which lacks an existing antibody, we considered a CPU-only approach: "using the antigen–nanobody relative configuration of 7S2S as a template, structurally superimpose RNF149's PA domain onto IL2RB to substitute the target." This superposition calculation itself takes only seconds on CPU, but its validity requires that the two domains **share a common fold**. TM-align measurements gave **TM-score = 0.23–0.26 (only 5/204 = 2% of Cα pairs aligned within 4 Å)**, which falls in the "unrelated fold" range (TM < 0.3). IL2RB (a fibronectin type III–type β-sandwich) and the RNF149 PA domain (a protease-associated fold) do not share a common backbone, so **target substitution via global superposition lacks geometric justification** and was not adopted. Measuring this compatibility in advance allowed us to avoid a seemingly plausible but incorrect shortcut.

<!-- [P8-7] -->
### 8.3 The wall we could not overcome — de novo design and local computational resources

<!-- [P8-8] -->
Since reuse of existing structures is not viable, a binding protein for the RNF149 PA domain can only be obtained through **de novo design**. The standard pipeline for this consists of three stages, of which the two rate-limiting stages require a GPU:

<!-- [P8-9] -->
| Stage | Tool | Feasible on local 7 GB CPU? |
|---|---|---|
| ① Backbone generation | RFdiffusion | ✗ Skill not available + GPU required |
| ② Sequence design | ProteinMPNN | ✓ Runs on CPU (but presupposes the backbone from ①) |
| ③ Fold validation | Boltz / Chai-1 / ESMFold2 | ✗ Effectively requires GPU |

<!-- [P8-10] -->
ProteinMPNN (②) runs on CPU, but without a valid complex pose conditioned on RNF149 (the product of ①, or a viable docking result), it cannot produce a meaningful design on its own. In addition, no remote GPU computing environment was set up in this session. **Therefore, the degrader design reached the identification of structural components and confirmation of the domain target (8.1), but the core work of binder generation and validation could not be carried out due to local computational resource constraints.** Once a GPU environment becomes available, the RNF149 PA domain structure and the 7S2S nanobody scaffold established in this Phase can be directly fed as input into the standard ①→②→③ pipeline — in that sense, this Phase provides the foundation for future design work.

<!-- [P8-11] -->
Deliverables: [RNF149 domain map](images/rnf149_domain_map.png) / [RNF149 full-length structure (AlphaFold)](files/RNF149_AF.pdb) / [RNF149 PA domain structure](files/RNF149_PA_domain.pdb) / [7S2S nanobody scaffold](files/nanobody_7S2S.pdb)

---

## Phase 9 — Clinical Value and Marketability of the IL2RB Degrader

<!-- [P9-1] -->
> The epidemiological, market, and drug information in this section is based on secondary sources obtained via web search during this session (peer-reviewed papers, disease databases, market research company press releases, and pharmaceutical company approval announcements). No primary verification of the original sources has been performed, and since figures vary across sources, the range and source type are explicitly indicated. The discussion of clinical value is strictly a hypothesis based on the computational findings presented in this analysis, and is not corroborated by clinical data.

<!-- [P9-2] -->
### 9.1 Pathophysiology of Sézary Syndrome

<!-- [P9-3] -->
Sézary syndrome (SS) is the **leukemic variant** of cutaneous T-cell lymphoma (CTCL), defined by the triad of **erythroderma, generalized lymphadenopathy, and clonal malignant T cells (Sézary cells) in the skin/blood/lymph nodes**. The malignant cells derive from skin-homing memory CD4⁺ T cells (CCR4⁺/CLA⁺); consistent with this, in the present analysis the CD4 T lineage accounted for 73% of the total, and the malignant cells displayed the hallmark features of KIR3DL2/TOX/GATA3 positivity and CD7 loss (Phase 3). Whereas mycosis fungoides (MF) is confined to the skin and progresses slowly, **SS is centered on the blood as the primary site of disease and is more aggressive with a poorer prognosis** (SS median survival is reported in the literature to be substantially shorter than that of MF). Diagnosis is based on the TNMB classification, with peripheral blood tumor burden (B classification) determining disease stage. Because cutaneous symptoms are slow and nonspecific, the disease is easily misdiagnosed as eczema or psoriasis, and diagnostic delay (reportedly on the order of several years on average) remains a challenge.

<!-- [P9-4] -->
### 9.2 Patient Numbers and Epidemiology

<!-- [P9-5] -->
- **Overall CTCL incidence** is approximately **6–10 cases per million per year** (US SEER: 8.55 per million for 2000–2018, an increasing trend from 6.4 per million in earlier periods). CTCL accounts for less than 1% of non-Hodgkin lymphoma.
- **SS accounts for approximately 3–5% of CTCL**, making it a rare disease, with **SS incidence alone reported at roughly 0.1–0.9 cases per million per year** (with substantial variation across sources). Median age at diagnosis is 60–71 years, with a male predominance (approximately 2:1).
- In Japan, based on the former Ministry of Health, Labour and Welfare patient survey, the number of SS patients is estimated at fewer than 1,000, with roughly 100–220 new cases annually.
- **Implication:** This is an extremely rare disease, making development as an **orphan drug** a realistic framework. While the small patient population constrains the absolute market size, orphan drug designation provides development incentives (market exclusivity and expedited review) and also creates conditions conducive to high pricing for a single agent.

<!-- [P9-6] -->
### 9.3 Existing Therapies and Unmet Medical Needs (UMN)

<!-- [P9-7] -->
Curative treatments for SS/CTCL are scarce (only allogeneic hematopoietic stem cell transplantation is curative in intent, but its application is limited), and most therapies aim at disease control and symptom (pruritus, skin lesion) palliation. The main systemic treatment options are as follows:

<!-- [P9-8] -->
| Drug Class | Representative Agent | Target | Mechanism of Action |
|---|---|---|---|
| Anti-CCR4 antibody | Mogamulizumab | CCR4 | Cell depletion via ADCC |
| HDAC inhibitor | Vorinostat/Romidepsin | HDAC1/2/3/6 | Epigenomic modification |
| Retinoid | Bexarotene | RXR | Transcriptional reprogramming |
| Anti-CD30 ADC | Brentuximab vedotin | CD30 | Cytotoxic payload delivery |
| **IL-2 receptor-targeted immunotoxin** | **Denileukin diftitox (Lymphir)** | **IL2RA (CD25)** | Cell depletion via diphtheria toxin fusion |
| Anti-CD52 antibody | Alemtuzumab | CD52 | Cell depletion |

<!-- [P9-9] -->
**Unmet needs:** Existing agents show limited response rates, and most produce only transient responses, with relapse and refractoriness common. For example, in the phase 3 trial (Study 302, NCT01871727) of denileukin diftitox (Lymphir), which was re-approved in 2024, the reported **objective response rate (ORR) was approximately 36% and complete response (CR) approximately 9%**, meaning disease remains in the majority of patients. There remains a strong need for **novel non-cross-resistant mechanisms for relapsed/refractory (r/r) cases** and for **repeat-dosable options without cumulative toxicity**.

<!-- [P9-10] -->
### 9.4 Market Size (Note on Tiering)

<!-- [P9-11] -->
Because market size varies by orders of magnitude depending on which population is being referenced, figures are presented here in tiers (all derived from market research company reports; the original methodologies have not been verified):
- **T-cell lymphoma (TCL) overall:** Roughly **USD 2.0–2.4 billion** as of 2024–2025, with multiple estimates projecting 4–9% annual growth toward 2030.
- **CTCL (SS + MF, etc.):** Smaller than the above, at roughly **USD ~500 million globally** (one estimate: ~USD 492 million in 2025 → ~USD 633 million in 2030, CAGR ~5%), though broader estimates range up to several billion USD, with substantial variation across sources.
- **SS alone:** Corresponds to a portion of CTCL (3–5% by case count) and represents only a small fraction of the CTCL market. It remains the case that this is **a rare-disease market of small absolute size**.
- **Implication:** This is not a disease area suited to a blockbuster strategy. The value lies not in "market size" but in **clear mechanistic differentiation and high unmet need within a rare disease**.

<!-- [P9-12] -->
### 9.5 Differentiation of the IL2RB Degrader Relative to Existing Therapies

<!-- [P9-13] -->
The hypothesis derived from this analysis — "targeting IL2RB (CD122) via an antibody-based degrader employing the transmembrane E3 ligase RNF149" — offers the following differentiation relative to the existing treatment landscape (all based on computational hypotheses; clinical validation remains a task for the future):

<!-- [P9-14] -->
1. **The IL-2 receptor axis is clinically validated, but the target subunit and mechanism differ.** The only approved IL-2 receptor-targeted drug, denileukin diftitox, is a cell-depleting agent that strikes the **α chain (CD25/IL2RA)** via a fusion toxin, and its clinical effect (ORR ~36%) derives from a cell-killing mechanism. The present hypothesis targets the **β chain (IL2RB/CD122)** by signal blockade/degradation. It is not appropriate to directly compare the effect sizes of IL2RA and IL2RB using a transcriptional-reprogramming metric (disease-axis reversal rate) — because for cell-depleting IL2RA, the transcriptional-reversal metric does not capture its true mechanism of action (cell death) (see the mechanism classification in Phase 7). The two are **complementary**, targeting the same clinically validated receptor axis (IL-2R) via different subunits and different mechanisms. The positioning of this hypothesis is therefore: **given that the IL-2 receptor axis is clinically validated, target the β chain — the core signal-transducing subunit — via a degradation mechanism faithful to the KO evidence.**
2. **The mechanism is neither "depletion" nor "neutralization," but "degradation."** Existing antibody drugs (mogamulizumab, alemtuzumab) and immunotoxins act via ADCC/toxin-mediated cell depletion. A degrader catalytically degrades the receptor protein itself, **nullifying both cis and trans ligand presentation** (circumventing the cis-presentation escape route reported for neutralizing antibodies). This is the mechanism most mechanistically faithful to the KO phenotype.
3. **Effect size equal to or greater than that of approved-drug targets (computationally).** In the Phase 5 benchmark, the disease-axis restoration rate for IL2RB KO exceeded that of clinically validated reprogramming-type drug targets (bexarotene's RXR, HDAC inhibitors' HDAC3).
4. **Novelty of the target discovery approach itself.** IL2RB does not emerge from expression-level or enrichment analysis of SS scRNA-seq alone (expression level and malignancy show no correlation; Phase 6 supplementary). It is a target that rose to the top only along the expression-independent axis of **downstream perturbation (KO) effects**, following a discovery path distinct from conventional expression-based target discovery.
5. **Potential for tissue selectivity on the degradation-machinery side.** The E3 ligase RNF149 shows relatively restricted expression in blood/lymphoid tissue (Phase 7.4; ~8-fold tissue selectivity in GTEx), potentially confining where the degrader functions to the hematopoietic system — offering theoretical room for **action biased toward T cells**, unlike small molecules that indiscriminately strike intracellular targets throughout the body.

<!-- [P9-15] -->
**Positioning within the competitive landscape:** Surveying approved drugs (mogamulizumab, denileukin diftitox, HDAC inhibitors, brentuximab) and the drugs in development (anti-KIR3DL2 lacutamab [Phase 3], JAK inhibitors tofacitinib/ritlecitinib, anti-CD47 magrolimab, CD5 CAR-T MB-105, etc.) by target × modality, **no drug — approved or in development — targets IL2RB (β chain), and none uses protein degradation (degrader) as its modality.** Notably, the fact that multiple JAK inhibitors, which block the JAK-STAT axis downstream, are currently in trials indirectly supports the mechanistic rationale of the present hypothesis, which directly strikes **IL2RB, the upstream receptor**. The table below visualizes this gap (pipeline information is secondary data obtained via web search covering 2024–2026, and no primary verification has been performed).

<!-- [P9-16] -->
![Competitive landscape of CTCL/SS therapeutics](images/competitor_landscape.png)

<!-- [P9-17] -->
Competitive landscape details: [competitor_landscape.csv](files/competitor_landscape.csv)

<!-- [P9-18] -->
### 9.6 Anticipated Clinical Value and Honest Limitations

<!-- [P9-19] -->
**Anticipated value:** (1) A **novel, non-cross-resistant mechanism** for r/r SS (distinct from any of the existing depletion-type, epigenetic-type, or retinoid-type approaches). (2) The possibility of **repeat dosing without cumulative toxicity**, owing to catalytic degradation. (3) Since IL2RB expression is uniform regardless of malignancy grade (Phase 6 supplementary), the target **may be retained across disease stages and differentiation states**. (4) A subset of RNF149×IL2RB co-expressing cells is present within the malignant population at a certain proportion (approximately 10% of malignant cells, up to ~50% in some patients), leaving room for **patient stratification based on co-expression rate (companion diagnostics)**.

<!-- [P9-20] -->
**Honest limitations:** Since anti-CD122 antibodies may also act on NK cells and memory CD8 T cells, **concerns about immune toxicity** remain (although previously reported anti-CD122 antibodies have shown no serious toxicity in clinical use). **No direct experimental track record yet exists** for IL2RB degradation via a degrader (the demonstrated targets of REULR/PROTAB are EGFR/PD-1, etc.). Furthermore, all of the computations supporting this hypothesis are **indirect inferences based on perturbations in healthy CD4 T cells**, and validation in SS cells themselves, along with confirmation of in vivo efficacy and safety, remains a prerequisite. Being a rare disease, patient recruitment for clinical trials also constitutes a practical constraint.

---

## Summary — Logical Chain of Target Discovery

<!-- [SUM-1] -->
This analysis started from **selecting the target disease that would make the fullest use of the CD4⁺ T-cell Perturb-seq data on hand**, and carried a single logical thread from disease description through to a therapeutic hypothesis:

<!-- [SUM-2] -->
0. **Target disease selection** → Using four evaluation axes (disease biology, druggability, connectivity to available data, and validity of a CD4-targeting strategy), Sézary syndrome was selected as Tier 1. Because "malignant CD4 = circulating effector cells," the connection to PBMC-derived Perturb-seq is ideal
1. **Data collection** → After rigorous label verification, public SS scRNA-seq data were finalized as 5 datasets comprising 24 samples
2. **Malignant cell identification** → Signature scoring defined 63,127 malignant Sézary T cells, reproducing hallmarks such as CD7 loss
3. **Disease mechanism** → Described via a co-expression network as two axes: JAK-STAT hyperactivation + AP-1/S100 gain, and loss of homeostasis/cytotoxicity
4. **Target discovery** → KO reversal in Perturb-seq ranked normalization targets, validated as equal to or exceeding already-approved drug targets
5. **Target selection** → Converged on IL2RB (β chain) based on druggability, localization, and systemic expression
6. **Modality** → A degrader faithful to the KO evidence; given membrane localization, LYTAC/AbTAC/PROTAB-type approaches, with RNF149 as the optimal machinery
7. **Implementation study** → Identified structural components for an IL2RB×RNF149 degrader (7S2S nanobody + RNF149 PA domain). However, the core of de novo binder design requires a GPU, so on local CPU the exploration ended at the structural-analysis groundwork stage
8. **Clinical value** → Despite SS being a rare disease, against the backdrop of the validity demonstrated by the single approved IL-2 receptor-targeted drug, this is differentiated as a novel non-cross-resistant mechanism that targets the β chain via degradation. The effect size is computationally equal to or greater than that of already-approved drug targets

### Therapeutic Hypothesis

<!-- [SUM-3] -->
**Target IL2RB (CD122) using antibody-based degradation induction (an AbTAC/PROTAB-type degrader) that exploits the transmembrane E3 ligase RNF149.** The aim is to block the IL-2/IL-15–JAK–STAT5 axis at the receptor level, restoring the aberrant transcriptional program of malignant Sézary T cells toward a healthy state. RNF149's blood/lymphoid restriction narrows the organs of action upon systemic administration, and its high expression in target cells ensures degradation efficiency.

### Key Limitations

<!-- [SUM-4] -->
- **Only 2 healthy donor controls** — the entire SS vs. healthy comparison bears this constraint.
- **The reversal analysis is indirect inference based on perturbations in healthy CD4 T cells** — a correlation-based prediction rather than the actual KO effect in SS cells themselves.
- **No proteomics data exist for SS patient T cells** — evaluation of the degradation machinery remains at the transcript level (a proxy for protein abundance).
- **There is no direct demonstrated instance of IL2RB degradation by a degrader** — the validated targets of REULR/PROTAB are EGFR/PD-1, etc.; applicability to IL2RB is an inference.
- **Degrader design did not reach de novo binder generation** — RNF149 has no existing antibody structure available for repurposing, and IL2RB and the RNF149 PA domain do not share a common fold (TM-score 0.23–0.26), so target substitution via structural superposition is also not feasible. The scaffold generation (RFdiffusion) and fold verification (Boltz, etc.) needed for de novo design require a GPU and could not be executed in the local CPU environment (7 GB, no GPU); the work stopped at identification of structural components (Phase 8).
- **Citations for degrader technology confirmed against original sources**: For REULR (*ACS Synth Biol* 2023, DOI 10.1021/acssynbio.2c00587), **the full text (PMC article body) was retrieved and confirmed** — five types of PA-TM-RING-type E3 nanobodies, including RNF167, degrade EGFR/EPOR/PD-1, and the text explicitly states that "RNF167 is highly expressed in many cell types." For PROTAB (*Nature* 2022, DOI 10.1038/s41586-022-05235-6 — "Antibody targeting of E3 ubiquitin ligases for receptor degradation"), **only the abstract was confirmed** (the full-text PDF could not have its text extracted and was not read); the abstract confirmed the gist of tumor-specific degradation of cell-surface receptors using RNF43/ZNRF3.
- **Perturb-seq dataset provenance:** the CD4⁺ T-cell Perturb-seq used here was **provided by the hackathon organizers**; authorship is Zhu, Dann et al., bioRxiv 2025 (GitHub `emdann/GWT_perturbseq_analysis_2025`).
- **Unverified citations** (treated as supporting hypothesis evidence rather than established fact): patent WO2022169872A1 (patent databases were out of scope for full-text retrieval), and toxicity/preclinical precedent for anti-CD122 antibodies (based on web search, original sources not verified).

### Analyses That Would Be Useful Next

<!-- [SUM-5] -->
- **Single-cell-level co-expression** of RNF149 and IL2RB (directly quantifying the proportion of malignant cells in which degradation could occur) → **Already performed:** 9.8% of malignant Sézary T cells were double-positive, varying widely by patient from 1.8–49.4% (median 13.2%). The co-expression rate is limited by the IL2RB-positive rate. Notably, at the cell level, the Sézary score shows no correlation between IL2RB expression and malignancy grade (ρ=0.012); IL2RB is expressed uniformly regardless of malignancy grade. Clinical stage (TNMB/B classification) could not be verified as it was not annotated in the GEO metadata.
- **De novo binder design** for the IL2RB×RNF149 degrader (RFdiffusion→ProteinMPNN→Boltz verification) → Requires a GPU computing environment. The structural components finalized in Phase 8 can be connected as input
- Checking the **robustness across patients and across datasets** of RNF149's blood/lymphoid selectivity
- Deeper investigation of the extent to which IL2RB degradation normalizes the downstream STAT5 target gene set
- Equivalent analysis of the **skin group (8 GSM)** (the portion of the original scope not yet undertaken)

## Appendix — Claude Science features used in this project

<!-- [METHODS-1] -->
This project was carried out end-to-end — from single-cell analysis, cross-referencing public databases, and partial retrieval of massive files, to structural analysis, primary-source verification of the literature, and interactive demo generation — using a combination of the Claude Science computational environment and **seven MCP connectors**. The table below summarizes the features used and, for each, the points at which usage went "beyond the basics."

<!-- [METHODS-2] -->
![Claude Science features used in this project](images/claude_science_methods.png)

<!-- [METHODS-3] -->
Notable operational ingenuities: (1) Completed integration of 179,880 cells even **under a 7 GB RAM, GPU-less constraint** (per-sample QC, slim HVG objects, sparse-matrix PCA with scaling omitted). (2) From a 16.8 GB Perturb-seq h5ad file, **retrieved only the needed log_fc layer (2.8 GB) via HTTP range requests**. (3) Where information conflicted across databases (Open Targets' erroneous NSD1 membrane localization), **corrected it using UniProt as the primary source**. (4) **Verified cited literature against the original sources**, distinguishing between full-text confirmation (REULR) and abstract-only confirmation (PROTAB) in the record. Feature details: [claude_science_methods.csv](files/claude_science_methods.csv)

---

## Data & Deliverables List

<!-- [DATA-1] -->
**Final integrated data:** pbmc_sezary_final.h5ad *(2.1 GB integrated AnnData — exceeds GitHub’s file-size limit; regenerate from GEO with [`code/00_save_final_anndata.py`](code/00_save_final_anndata.py), or request separately)* — AnnData including QC, annotation, malignancy determination, and all embeddings (179,880 cells × 28,278 genes)

<!-- [DATA-2] -->
**Key data tables:**

<!-- [DATA-3] -->
- [sezary_ctcl_singlecell_datasets.csv](files/sezary_ctcl_singlecell_datasets.csv) — Dataset annotations
- [sezary_PBMC_group.csv](files/sezary_PBMC_group.csv) — PBMC group manifest
- [malignant_vs_healthy_DE.csv](files/malignant_vs_healthy_DE.csv) — Malignant vs. healthy DE
- [sample_summary.csv](files/sample_summary.csv) — Malignant proportion by sample
- [cd4_network_hubs.csv](files/cd4_network_hubs.csv) — CD4 network hubs
- [reversal_combined_ranking.csv](files/reversal_combined_ranking.csv) — KO reversal combined ranking
- [drug_target_reversal.csv](files/drug_target_reversal.csv) — Reversal rate of drug targets
- [candidate_localization_druggability.csv](files/candidate_localization_druggability.csv) — Localization and druggability
- [degrader_machinery_expression.csv](files/degrader_machinery_expression.csv) — Expression of degrader machinery
- [degrader_machinery_tissue_selectivity.csv](files/degrader_machinery_tissue_selectivity.csv) — Tissue selectivity of degrader machinery

<!-- [DATA-4] -->
*(All figures are embedded within the main text. CSVs are also linked from the sections of each phase.)*

---

<!-- [DATA-5] -->
*This report is a computational analysis based on public data (GEO scRNA-seq, Perturb-seq, GTEx, HPA, Open Targets, UniProt, PRIDE, STRING) and the literature. It is intended for the generation of therapeutic hypotheses, and clinical application requires experimental validation. Individual clinical decisions should be made by the attending physician based on the patient's information.*

