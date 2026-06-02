"""
network_builder.py
===================

Build the two network layers analyzed in this project:

- The **contact network**: a weighted, undirected graph where an edge
  (i, j) has weight equal to the cumulative face-to-face contact
  duration (seconds) between students i and j.
- The **friendship network**: an undirected, unweighted graph obtained
  by symmetrizing the directed friendship survey (an edge exists if
  at least one of the two students named the other as a friend).
"""

from __future__ import annotations
import pandas as pd
import networkx as nx


def build_contact_network(prox: pd.DataFrame) -> nx.Graph:
    """Construct the weighted undirected contact network.

    Each 20-second co-occurrence row in ``prox`` contributes 20 seconds
    of contact duration to the edge weight between the two students
    involved.

    Parameters
    ----------
    prox : pd.DataFrame
        Output of :func:`data_loader.load_proximity`, with columns
        ``t, i, j, Ci, Cj``.

    Returns
    -------
    networkx.Graph
        Nodes carry a ``class`` attribute (the student's class label).
        Edges carry a ``weight`` attribute (total contact duration, seconds).
    """
    pair_dur = prox.groupby(["i", "j"]).size().reset_index(name="count")
    pair_dur["weight"] = pair_dur["count"] * 20  # each row = 20 seconds

    G = nx.Graph()
    for _, row in pair_dur.iterrows():
        if G.has_edge(row["i"], row["j"]):
            G[row["i"]][row["j"]]["weight"] += row["weight"]
        else:
            G.add_edge(row["i"], row["j"], weight=row["weight"])

    node_class = {}
    for _, row in prox.iterrows():
        node_class[row["i"]] = row["Ci"]
        node_class[row["j"]] = row["Cj"]
    nx.set_node_attributes(G, node_class, "class")

    return G


def build_friendship_network(fr: pd.DataFrame, restrict_to: set | None = None) -> nx.Graph:
    """Construct the symmetrized, undirected friendship network.

    Parameters
    ----------
    fr : pd.DataFrame
        Output of :func:`data_loader.load_friendship`, with columns ``i, j``.
    restrict_to : set, optional
        If given, the returned graph is restricted to this set of node IDs
        (typically the node set of the contact network, so that both
        layers are comparable on the same population).

    Returns
    -------
    networkx.Graph
        Undirected, unweighted friendship graph.
    """
    G = nx.Graph()
    for _, row in fr.iterrows():
        G.add_edge(row["i"], row["j"])

    if restrict_to is not None:
        keep = set(G.nodes()) & set(restrict_to)
        G = G.subgraph(keep).copy()

    return G
