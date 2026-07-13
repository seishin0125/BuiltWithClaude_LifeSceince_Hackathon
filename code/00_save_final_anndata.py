"""
Final — save integrated AnnData
Writes pbmc_sezary_final.h5ad (179,880 × 28,278).

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 425e84c0-63f3-45a4-9eee-bbad6131990d
Declared inputs: [['pbmc_lognorm_full.h5ad', '0703468d-34db-4fc9-afe2-d8ccacd8b209']]
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import scanpy as sc, numpy as np, gc, warnings, os
warnings.filterwarnings("ignore")

slim = sc.read_h5ad("pbmc_annotated.h5ad")

final = sc.read_h5ad("/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/944ee09e-6505-4821-9beb-ea5ab1a336b8/v0703468d_pbmc_lognorm_full.h5ad")
final = final[slim.obs_names].copy()

for c in ["leiden", "cell_type", "lineage", "sezary_score", "malignancy"]:
    final.obs[c] = slim.obs[c].values

final.obsm["X_pca"] = slim.obsm["X_pca"]
final.obsm["X_pca_harmony"] = slim.obsm["X_pca_harmony"]
final.obsm["X_umap"] = slim.obsm["X_umap"]
final.var["highly_variable"] = final.var_names.isin(slim.var_names)

print("final:", final.shape)
print("obs cols:", list(final.obs.columns))
print("obsm:", list(final.obsm.keys()))

final.write("pbmc_sezary_final.h5ad")
print(f"saved pbmc_sezary_final.h5ad {round(os.path.getsize('pbmc_sezary_final.h5ad')/1e6)}MB")