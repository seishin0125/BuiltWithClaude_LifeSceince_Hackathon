"""
Phase 4 — CD4 co-expression network
Co-expression + STRING PPI network.

Provenance: reconstructed from Claude Science artifact lineage.
Producing artifact version_id: 37b50200-e3a9-43af-841e-8e41bd324ce3
Declared inputs: (in-memory state from prior pipeline steps)
Environment: sc-pbmc (scanpy 1.11.5, anndata 0.12.19, numpy 2.4, harmonypy)

NOTE: This project was executed interactively under a 7 GB RAM / no-GPU
constraint. These scripts are the *producing code of each key artifact*
extracted from lineage — they are faithful to what was run, but are not a
single end-to-end pipeline. See REPRODUCIBILITY.md for the intended run order
and the data/compute prerequisites each step assumes.
"""

import json, numpy as np, pandas as pd, networkx as nx

genes = json.load(open('/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/c93b11a3-ef4f-427a-8aa9-4cdafa54757d/vf29e8e63_network_genes.json'))
mod_map = json.load(open('/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/489495e6-bdf5-4d69-8540-c7741270d5ca/v5763f44b_module_map.json'))
C_ss = np.load('/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/58388171-aec0-4142-958e-38dd8e581b33/vefefa838_corr_ss.npy')
strnet = json.load(open('/home/seishin/.claude-science/orgs/36c9973f-c11c-416e-8d56-c6b8806bb829/artifacts/proj_2267f54336c9/f06d1c7a-c287-40c4-9bd0-eb43334b6d58/vd1eebf12_string_network.json'))

# Read cd4_network_nodes.csv - need logFC per gene
# Reconstruct from DE data available in the trace context
# nodes_df is needed for logFC values - load from cd4_network_nodes.csv
nodes_df = pd.read_csv('cd4_network_nodes.csv').set_index('gene')

# STRING PPIエッジ(名前ベース)
name2q = {}
for n in strnet["nodes"]:
    name2q[n.get("preferred_name", n.get("query"))] = n.get("query")
str_edges = set()
for e in strnet["edges"]:
    a = name2q.get(e.get("a"), e.get("a"))
    b = name2q.get(e.get("b"), e.get("b"))
    if a in genes and b in genes:
        str_edges.add(tuple(sorted((a, b))))
print("STRING edges mapped to nodes:", len(str_edges))

# ネットワーク構築: STRING PPI + 強い共発現(|r|>0.2)
G = nx.Graph()
G.add_nodes_from([g for g in genes if g in mod_map])
for i in range(len(genes)):
    for j in range(i + 1, len(genes)):
        gi_ = genes[i]
        gj = genes[j]
        if gi_ not in mod_map or gj not in mod_map:
            continue
        r = C_ss[i, j]
        ppi = tuple(sorted((gi_, gj))) in str_edges
        if abs(r) > 0.2 or ppi:
            G.add_edge(gi_, gj, weight=abs(r), coexp=abs(r) > 0.2, ppi=ppi)
G.remove_nodes_from([n for n in list(G.nodes()) if G.degree(n) == 0])
print("final network:", G.number_of_nodes(), "nodes,", G.number_of_edges(), "edges")

# numpy型をネイティブ型に変換
for u, v, d in G.edges(data=True):
    d["weight"] = float(d["weight"])
    d["coexp"] = bool(d["coexp"])
    d["ppi"] = bool(d["ppi"])
for n, d in G.nodes(data=True):
    d.clear()
    d["module"] = int(mod_map[n])
    d["logFC"] = float(nodes_df.loc[n, "logFC"])
nx.write_gexf(G, "cd4_network.gexf")
print("saved cd4_network.gexf |", G.number_of_nodes(), "nodes,", G.number_of_edges(), "edges")