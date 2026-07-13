"""
Phase 1 — Download GEX matrices for the 24 PBMC GSM samples from GEO.

These 24 samples span 5 GEO series (GSE124899, GSE146586, GSE171811,
GSE182861, GSE207679) and were verified by hand to be Sézary-syndrome PBMC
or same-dataset healthy/patient-nonmalignant controls. The sample manifest
lives in files/sezary_scRNAseq_sample_manifest.csv.

The Claude Science sandbox routes outbound HTTP through a proxy; plain
urllib failed (Errno 111) and curl (which honours the proxy env vars) was
used instead. On a normal machine, urllib/requests works directly — remove
the curl indirection.
"""
import subprocess, os

# (supplementary-file URLs were resolved per-GSM from the GEO series pages;
#  the manifest CSV lists every GSM accession used.)
# Example pattern for one GSM's 10x triplet:
def fetch(url, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # proxy-aware download (sandbox). On a normal host: urllib.request.urlretrieve(url, out)
    subprocess.run(["curl","-fsSL","-o",out,url], check=True)

# See sezary_scRNAseq_sample_manifest.csv for the full accession list.
# GEO supplementary files: https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSMxxxxxxx&format=file
