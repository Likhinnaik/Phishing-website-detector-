# Graph Representation and Graph Features

## Project: PhishGraph

### 1. Introduction
Graph Representation is used to represent websites and their relationships in the form of a graph. In PhishGraph, it helps analyse connections between websites to support phishing website detection.

### 2. What is Graph Representation?

A graph is a data structure consisting of:

- **Nodes:** Represent websites or URLs (feature vectors in the dataset).
- **Edges:** Represent relationships between websites based on feature similarity.
- **Neighbours:** Websites directly connected to another website in the similarity graph.
- **Degree:** Number of connections connected to a node.

A graph is represented as:

`G = (V, E)`

Where:
- `V` represents the set of nodes.
- `E` represents the set of edges.

### 3. Example

Consider three websites:

- `site-a.com`
- `site-b.com`
- `site-c.com`

If `site-a.com` is related to `site-b.com` (their feature similarity meets the adjacency threshold), an edge connects them. Similarly, another edge can connect `site-b.com` and `site-c.com`.

This creates a graph showing relationships between websites.

### 4. Graph Features (Used in PhishGraph)

**1. Degree**

Degree represents the number of connections a website has with other websites. In PhishGraph (`phishguard/graph_analytics.py`), node degrees are computed from the thresholded adjacency matrix to report `mean_degree` and `max_degree`.

**2. Neighbours**

Neighbours are the websites directly connected to a particular website. In PhishGraph (`phishguard/clustering.py`), neighbour traversal (BFS) over the adjacency matrix is used to group connected URLs into campaigns.

**3. Similarity**

Similarity measures how closely two websites' features are related. PhishGraph computes a pairwise RBF (Radial Basis Function) affinity/similarity matrix (`W`) in `phishguard/graph_analytics.py` and `phishguard/clustering.py` to construct graph edges when similarity exceeds a threshold.

**4. Additional Implemented Graph Metrics (`phishguard/graph_analytics.py`)**

- **Homophily Index:** Measures the percentage of edges connecting nodes of the same class (phishing-to-phishing or legitimate-to-legitimate).
- **Average Clustering Coefficient:** Measures how tightly nodes form local triangles in the graph.
- **Normalized Graph Laplacian:** Used to evaluate graph manifold smoothness (`spectral_laplacian_trace`).
- **Personalized PageRank (PPR):** Measures proximity/influence from known phishing seed nodes.

### 5. Importance of Graph Representation

- Helps identify relationships between websites.
- Provides additional information beyond individual URL features.
- Helps analyse suspicious website connections and campaign clusters.
- Supports graph-based semi-supervised machine learning (`LabelSpreading`).

### 6. Workflow

```text
Website Data
     |
     v
Create Nodes
     |
     v
Identify Relationships (RBF Similarity)
     |
     v
Create Edges (Thresholded Adjacency)
     |
     v
Graph Construction
     |
     v
Extract Graph Features & Analytics
```

### 7. Conclusion

Graph Representation helps PhishGraph understand relationships between websites. By using nodes, edges, and the implemented graph features, the system can analyse website connections and support phishing detection.
