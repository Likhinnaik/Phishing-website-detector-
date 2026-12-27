# Graph Model Features

## Project: PhishGraph

### 1. Introduction

Graph Model Features describe the connections and relationships between websites in a graph. These features help analyse website behaviour and support phishing website detection.

### 2. Important Graph Model Features

**1. Nodes** *(Implemented)*

Nodes represent websites or URLs (feature vectors) in the graph (`phishguard/graph_analytics.py`, `phishguard/model.py`).

**2. Edges** *(Implemented)*

Edges represent connections or relationships between websites, created when pairwise RBF similarity meets the adjacency threshold (`phishguard/graph_analytics.py`, `phishguard/clustering.py`).

**3. Degree** *(Implemented)*

Degree represents the number of direct connections a website has with other websites (`mean_degree` and `max_degree` in `phishguard/graph_analytics.py`).

**4. Neighbours** *(Implemented)*

Neighbours are the websites directly connected to a particular website, traversed via BFS in `phishguard/clustering.py` to group related URLs into campaigns.

**5. Common Neighbours** *(Conceptual — not calculated in current code)*

Common neighbours are shared connections between two websites. This is a standard graph concept and is not currently computed in PhishGraph.

**6. Graph Density** *(Conceptual — not calculated in current code)*

Graph density measures how connected the complete graph is. This is a standard graph concept and is not currently computed in PhishGraph.

**7. Similarity** *(Implemented)*

Similarity measures how closely two websites' features are related, computed via the pairwise RBF affinity/similarity matrix (`W`) in `phishguard/graph_analytics.py` and `phishguard/clustering.py`.

**8. Labels** *(Implemented)*

Labels represent website categories such as Phishing (`1`) and Legitimate (`0`), used in `LabelSpreading` (`phishguard/model.py`) and homophily calculation (`phishguard/graph_analytics.py`).

### 3. Importance of Graph Model Features

- Helps understand website relationships.
- Identifies connection patterns.
- Provides additional information for machine learning.
- Supports graph-based analysis.
- Helps analyse similarities between websites.

### 4. Application in PhishGraph

The graph model supports phishing website detection through the following steps:

1. Collect website and domain information.
2. Represent websites as nodes.
3. Create edges using defined relationships (RBF similarity).
4. Calculate relevant graph features (such as degree, homophily index, clustering coefficient, and Personalized PageRank).
5. Prepare similarity information.
6. Apply graph-based machine learning (`LabelSpreading`).
7. Pass relevant results to the fuzzy-logic decision stage.

### 5. Workflow

```text
Website Information
       |
       v
Graph Construction
       |
       v
Nodes and Edges
       |
       v
Graph Feature Extraction
       |
       v
Similarity Analysis
       |
       v
Graph ML
       |
       v
Phishing Website Detection
```

### 6. Benefits

- Improves relationship-based analysis.
- Helps identify website connection patterns.
- Supports machine learning.
- Provides structural information about websites.

### 7. Limitations

- Depends on accurate website relationship data.
- Incorrect connections may affect results.
- Graph features alone cannot confirm phishing.
- Model performance must be evaluated using test data.

### 8. Conclusion

Graph Model Features help analyse website relationships and graph structure. Implemented features such as nodes, edges, degree, neighbours, similarity, and labels support PhishGraph in analysing potentially suspicious websites, while standard concepts like common neighbours and graph density remain optional future extensions.
