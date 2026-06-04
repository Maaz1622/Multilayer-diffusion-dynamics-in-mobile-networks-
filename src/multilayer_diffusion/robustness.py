"""
robustness.py
=============

Network robustness analysis under sequential node removal, comparing
random-failure and targeted-attack (highest-degree-first) strategies.
Tracks the fractional size of the giant connected component (GCC) as
nodes are removed.
"""

from __future__ import annotations
import random
import networkx as nx


def resilience_simulation(G: nx.Graph, mode: str = "random",
                           n_steps: int | None = None,
                           n_trials: int = 10,
                           seed: int | None = None) -> list[float]:
    """Simulate sequential node removal and track GCC fragmentation.

    Parameters
    ----------
    G : networkx.Graph
        The network to test.
    mode : {"random", "targeted"}
        "random" removes nodes in random order (averaged over ``n_trials``
        random orderings). "targeted" removes the highest-degree
        remaining node at each step (deterministic).
    n_steps : int, optional
        Number of removal steps to simulate. Defaults to the full
        node count.
    n_trials : int
        Number of repetitions to average over (only meaningful for
        ``mode="random"``; ignored for ``mode="targeted"``).
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    list of float
        GCC fraction (relative to original node count) after each
        removal step, from 0 removed nodes to ``n_steps`` removed.
    """
    if seed is not None:
        random.seed(seed)

    n_total = G.number_of_nodes()
    if n_steps is None:
        n_steps = n_total - 1

    if mode == "random":
        trial_curves = []
        for _ in range(n_trials):
            order = list(G.nodes())
            random.shuffle(order)
            trial_curves.append(_gcc_curve(G, order[:n_steps], n_total))
        # average across trials, position by position
        return [sum(vals) / len(vals) for vals in zip(*trial_curves)]

    elif mode == "targeted":
        H = G.copy()
        curve = [len(max(nx.connected_components(H), key=len)) / n_total]
        for _ in range(n_steps):
            if H.number_of_nodes() == 0:
                curve.append(0.0)
                continue
            top_node = max(H.degree(), key=lambda x: x[1])[0]
            H.remove_node(top_node)
            if H.number_of_nodes() == 0:
                curve.append(0.0)
            else:
                curve.append(len(max(nx.connected_components(H), key=len)) / n_total)
        return curve

    else:
        raise ValueError(f"Unknown mode: {mode!r}. Use 'random' or 'targeted'.")


def _gcc_curve(G: nx.Graph, removal_order: list, n_total: int) -> list[float]:
    """Helper: GCC fraction after removing nodes in the given order."""
    H = G.copy()
    curve = [len(max(nx.connected_components(H), key=len)) / n_total]
    for node in removal_order:
        H.remove_node(node)
        if H.number_of_nodes() == 0:
            curve.append(0.0)
        else:
            curve.append(len(max(nx.connected_components(H), key=len)) / n_total)
    return curve
