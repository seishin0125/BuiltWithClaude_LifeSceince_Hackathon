# 3-Minute Demo Video Script & Screen Layout

Recording guide. Sharing your screen and following this flow will fit into about 3 minutes. Times are approximate.

---

### [0:00–0:25] Hook — Question and Reverse-Engineering Approach
**Screen:** Open [`research_writeup.html`](research_writeup.html) and display the Executive Summary and Phase 0

> "In drug discovery, you normally pick a disease first and then look for data. This time we did the opposite. What we had on hand was CD4⁺ T-cell Perturb-seq — a genome-wide knockout experiment. We started from the question: what disease could make the most of this asset? Using a four-layer evaluation framework, we landed on Sézary syndrome, where malignant T cells circulate in the blood."

---

### [0:25–1:00] Data Integration (Showcasing Claude Use)
**Screen:** Scroll to the Phase 1–2 UMAP plots (by dataset, by disease, by cell type)

> "Using Claude Science, we searched across GEO, validated each label one by one, and settled on 5 datasets and 24 samples. Under severe constraints — 7GB locally, no GPU — we integrated 180,000 cells using Harmony. With per-sample QC and slimming, we kept the pipeline running to completion without stalling."
> "Using a malignancy signature, we identified 63,000 malignant Sézary T cells. We were also able to reproduce diagnostic hallmarks such as CD7 loss."

---

### [1:00–1:45] Core Discovery — KO Reversal and IL2RB
**Screen:** Phase 5 KO reversal scatter plot → disease-axis reversion rate bar chart → drug benchmark figure

> "Here's the core of it. From Perturb-seq's 16.8GB file, we range-fetched only the 2.8GB layer we needed. We scored 34,000 knockouts on how much each one reverted SS expression states toward the healthy direction."
> "The top hit was IL2RB, CD122. Its effect size is about 2x that of already-approved drug targets. Crucially, this target shows no correlation with expression levels in SS — meaning it would never be found by conventional expression analysis alone. It's a target that only becomes visible with perturbation data."

---

### [1:45–2:30] Interactive Demo (Going for the Demo)
**Screen:** Switch to [`target_explorer.html`](target_explorer.html). Select IL2RB and actually click through to show downstream normalized genes, druggability, and degrader suitability updating live

> "This is a hands-on demo. Select a gene, and you instantly see its shift along the disease axis, downstream genes that get normalized, druggability, and degrader suitability. When you select IL2RB, it comes out on top."
> "Since IL2RB is a membrane protein, small molecules are difficult. So we proposed an antibody-based degradation approach — a degrader. The E3 ligase driving degradation, RNF149, is localized to blood and lymphoid tissue, which could make this a T-cell-focused therapy."

---

### [2:30–3:00] Impact and Closing
**Screen:** Phase 9 competitive landscape table → methods summary table

> "Looking across existing drugs and pipelines in development, there are zero competitors targeting IL2RB's β chain, and zero competitors using a degradation modality. It's white space."
> "From disease selection to data integration, target identification, modality, and clinical value — all done end-to-end using 7 MCP connectors plus single-cell, structural, and literature tools, entirely within Claude Science. This is a case of drilling down to a target invisible to expression analysis, using functional genomics."

---

### Recording Tips
- Only two screens ([`research_writeup.html`](research_writeup.html) and [`target_explorer.html`](target_explorer.html)) — switching between these two is enough
- For the explorer, **make sure to actually click** to show it working live (this boosts the Demo score)
- Round off numbers and state them decisively — e.g., "about 2x," "zero competitors" — for clarity
- 3 minutes is short. Don't aim for a single perfect take — it's fine to record each segment separately and stitch them together
