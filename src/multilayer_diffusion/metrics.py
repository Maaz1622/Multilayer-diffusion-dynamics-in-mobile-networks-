"""
metrics.py
==========

Structural metrics and centrality measures for a graph, plus community
detection via greedy modularity optimization.
"""

from __future__ import annotations
import networkx as nx
import pandas as pd
from networkx.algorithms.community import greedy_modularity_communities


def compute_metrics(G: nx.Graph, name: str = "") -> dict:
    """Compute standard structural metrics for a graph.

    Parameters
    ----------
    G : networkx.Graph
        The network to analyze.
    name : str
        Optional label, included in the returned dict for convenience.

    Returns
    -------
    dict
        Keys: nodes, edges, density, avg_degree, max_degree, clustering,
        transitivity, diameter (of the largest connected component),
        avg_path (of the largest connected component), gcc_fraction.
    """
    degrees = [d for _, d in G.degree()]
    gcc_nodes = max(nx.connected_components(G), key=len)
    gcc = G.subgraph(gcc_nodes)

    return {
        "name": name,
        "nodes": G.number_of_nodes(),
        "edges": G.number_of_edges(),
        "density": nx.density(G),
        "avg_degree": sum(degrees) / len(degrees),
        "max_degree": max(degrees),
        "clustering": nx.average_clustering(G),
        "transitivity": nx.transitivity(G),
        "diameter": nx.diameter(gcc),
        "avg_path": nx.average_shortest_path_length(gcc),
        "gcc_fraction": len(gcc_nodes) / G.number_of_nodes(),
    }


def get_centralities(G: nx.Graph) -> pd.DataFrame:
    """Compute degree, betweenness, closeness and eigenvector centrality.

    Parameters
    ----------
    G : networkx.Graph

    Returns
    -------
    pd.DataFrame
        Indexed by node ID, columns: Degree, Betweenness, Closeness, Eigenvector.
    """
    dc = nx.degree_centrality(G)
    bc = nx.betweenness_centrality(G)
    cc = nx.closeness_centrality(G)
    ec = nx.eigenvector_centrality(G, max_iter=1000)

    return pd.DataFrame({
        "Degree": dc, "Betweenness": bc, "Closeness": cc, "Eigenvector": ec,
    })


def detect_communities(G: nx.Graph):
    """Detect communities via greedy modularity optimization.

    Parameters
    ----------
    G : networkx.Graph

    Returns
    -------
    tuple
        (list of communities as frozensets, modularity score Q)
    """
    communities = list(greedy_modularity_communities(G))
    Q = nx.algorithms.community.modularity(G, communities)
    return communities, Q
