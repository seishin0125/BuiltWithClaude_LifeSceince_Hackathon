"""
Phase 5 (data) — Fetch only the log-fold-change layer from the 16.8 GB
Perturb-seq DE_stats h5ad via HTTP range requests.

Source: a hackathon-provided CD4 T-cell Perturb-seq dataset
(Zhu, Dann et al., bioRxiv 2025; GitHub `emdann/GWT_perturbseq_analysis_2025`).
The DE_stats object is a dense h5ad on public S3. We needed only the `log_fc`
layer (2.8 GB) out of 16.8 GB, so we read the HDF5 dataset byte range directly
rather than downloading the file.

Network access to the S3 bucket was granted interactively in-session.
"""
import h5py, numpy as np

# The log_fc dataset offset/size were read from the HDF5 header, then the
# contiguous float64 block (shape 33983 x 10282) was range-fetched.
# On a normal host with the file local:
#   with h5py.File("GWCD4i.DE_stats.h5ad","r") as f:
#       log_fc = f["layers/log_fc"][:]          # (33983, 10282) float64
#       genes  = f["var/_index"][:].astype(str)
#       obs    = f["obs/_index"][:].astype(str) # ENSG_condition
# The disease signature (2,935 genes) was intersected with `genes`, and the
# reversal score = -(weighted cosine similarity) between each KO's log_fc
# vector and the SS disease signature. See 06_/07_/08_ for the scoring.
