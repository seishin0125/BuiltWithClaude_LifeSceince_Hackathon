# Reproducibility

## What this repository contains

This project identifies **IL2RB (CD122)** as a candidate drug target for Sézary
syndrome by integrating public single-cell data with a genome-scale Perturb-seq
screen. The repository is organized as:

```
research_writeup.html      # full report, Phase 0–9, figures embedded (open in a browser)
slide_deck.html            # 11-slide presentation deck (self-contained)
target_explorer.html       # interactive target explorer (136 genes)
SUMMARY.md                 # one-page written summary
DEMO_SCRIPT.md / SLIDE_SCRIPT.md   # narration for the video
code/                      # per-artifact producing code (see "honest scope" below)
files/                     # data files the report references (CSV / PDB / manifest)
```

## Honest scope of the code (please read)

This analysis was run **interactively** in Claude Science on a machine with
**7 GB RAM and no GPU**. That constraint shaped everything: samples were
processed one at a time, a slimmed 2,000-HVG object was used for PCA /
integration / clustering, and the full pipeline was ~100 notebook cells rather
than one script.

The scripts in `code/` are the **producing code of each key artifact**,
extracted faithfully from Claude Science's artifact lineage. They are accurate
to what was actually run for that figure or object. However:

- They are **not a single push-button pipeline.** Several steps consume
  in-memory AnnData state from earlier steps rather than reading a file.
- The two largest inputs are **not bundled** (see below), so the scripts will
  not run end-to-end without first obtaining that data.

We chose to ship the real per-step code with this caveat, rather than a
cleaned-up script that was never actually executed.

## Data prerequisites (not in this repo)

| Data | Size | How to obtain |
|---|---|---|
| Raw GEX matrices (24 GSM, 5 GEO series) | ~0.8 GB | [`code/phase1_download_geo.py`](code/phase1_download_geo.py) + [`files/sezary_scRNAseq_sample_manifest.csv`](files/sezary_scRNAseq_sample_manifest.csv) (GEO accessions) |
| `pbmc_sezary_final.h5ad` (integrated, annotated) | 2.1 GB | Regenerate from steps 01→02, or export from the Claude Science artifact store |
| Perturb-seq `DE_stats` log_fc layer | 2.8 GB of a 16.8 GB file | [`code/phase5_perturbseq_range_fetch.py`](code/phase5_perturbseq_range_fetch.py); hackathon-provided dataset (Zhu, Dann et al., bioRxiv 2025; GitHub `emdann/GWT_perturbseq_analysis_2025`) |

## Intended run order

1. [`code/phase1_download_geo.py`](code/phase1_download_geo.py) — download the 24 GEX matrices (manifest in `files/`)
2. [`code/00_save_final_anndata.py`](code/00_save_final_anndata.py) ← preceded by per-sample QC → concat (outer join, 28,278 genes) → normalize → HVG → PCA → **Harmony** → Leiden → UMAP. Steps `01_` and `02_` show the integration/annotation code that produces the embeddings and labels in the final object.
3. `code/03_`, `04_` — malignant-cell identification and DE (Sézary signature: KIR3DL2/TOX/GATA3/DNM3/PLS3/TWIST1/EPHA4, z-score mean; malignant = CD4 T ∧ score>0.017 ∧ disease==SS)
4. `code/05_` — CD4 co-expression network (+ STRING PPI)
5. [`code/phase5_perturbseq_range_fetch.py`](code/phase5_perturbseq_range_fetch.py) → `06_`, `07_`, `08_` — KO reversal scoring, disease-axis reversal rate, drug-target benchmark
6. `code/09_` — Open Targets tractability buckets (localization corrected against UniProt)
7. `code/10_` — RNF149 domain map (AlphaFold model)

## Environment

```
conda create -n sc-pbmc python=3.11
pip install -r code/requirements.txt
```

Exact versions are pinned in [`code/requirements.txt`](code/requirements.txt) (scanpy 1.11.5, anndata
0.12.19, numpy 2.4, harmonypy 2.0, etc.). Phase 8 structural analysis
(biotite, tmtools) ran in a separate lightweight environment.

## Key parameters (as run)

- QC: `min_genes≥200`, `total_counts≥500`, `pct_counts_mt<15`; doublets via `sc.pp.scrublet`
- Gene join across datasets: **outer** (union = 28,278 genes; preserves all markers)
- PCA on log-normalized sparse matrix (scale step skipped to avoid densification); 30 PCs
- Batch integration: **harmonypy** called directly (per-sample batch key)
- Clustering: Leiden `resolution=1.0` → 32 clusters
- Reversal score = −(weighted cosine similarity) between each KO's log_fc vector and the SS disease signature (2,935 shared genes); confidence filter: on-target KD significant & ≥50 target cells & ≥5 trans genes (7,822 perturbations pass)

## Limitations

Computational hypothesis generation, not experimental validation. Only 2 true
healthy-donor control samples; reversal analysis is indirect (perturbations
measured in healthy CD4 T cells); no direct evidence of IL2RB degradation; de
novo binder design was not performed (GPU unavailable).
