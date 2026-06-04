"""
epidemic.py
===========

Stochastic SIR (Susceptible-Infectious-Recovered) epidemic simulation on
a weighted contact network, following the methodology of Fournet & Barrat
(2016): a susceptible node in contact with an infectious neighbor becomes
infected at a rate proportional to beta * w_ij / w_max.
"""

from __future__ import annotations
import random
import networkx as nx


def sir_simulation(G: nx.Graph, beta_over_mu: float, mu: float = 0.1,
                    n_runs: int = 300, weighted: bool = True,
                    seed: int | None = None) -> list[float]:
    """Run repeated stochastic SIR simulations on a network.

    Parameters
    ----------
    G : networkx.Graph
        Network with a ``weight`` edge attribute (contact duration).
    beta_over_mu : float
        Ratio of infection rate to recovery rate (the control parameter).
    mu : float
        Recovery rate (probability an infectious node recovers per step).
    n_runs : int
        Number of independent stochastic simulations to run.
    weighted : bool
        If True, infection probability along an edge is scaled by the
        edge's weight relative to the maximum edge weight in the graph.
        If False, all edges are treated as equally likely to transmit.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    list of float
        Final epidemic size (fraction of population ever infected) for
        each of the ``n_runs`` simulations.
    """
    if seed is not None:
        random.seed(seed)

    beta = beta_over_mu * mu
    nodes = list(G.nodes())
    n = len(nodes)

    weights = nx.get_edge_attributes(G, "weight")
    w_max = max(weights.values()) if weighted and weights else 1.0

    outcomes = []
    for _ in range(n_runs):
        state = {node: "S" for node in nodes}
        seed_node = random.choice(nodes)
        state[seed_node] = "I"
        infectious = {seed_node}
        recovered = set()

        while infectious:
            new_infectious = set()
            new_recovered = set()
            for node in infectious:
                for neighbor in G.neighbors(node):
                    if state[neighbor] == "S":
                        if weighted:
                            w = G[node][neighbor].get("weight", 1.0)
                            p_inf = beta * (w / w_max)
                        else:
                            p_inf = beta
                        p_inf = min(p_inf, 1.0)
                        if random.random() < p_inf:
                            new_infectious.add(neighbor)
                if random.random() < mu:
                    new_recovered.add(node)

            for node in new_infectious:
                state[node] = "I"
            for node in new_recovered:
                state[node] = "R"
                infectious.discard(node)
                recovered.add(node)
            infectious |= new_infectious
            infectious -= new_recovered

        total_ever_infected = len(recovered) + len(infectious)
        outcomes.append(total_ever_infected / n)

    return outcomes


def epidemic_summary(outcomes: list[float], threshold: float = 0.2) -> dict:
    """Summarize a batch of SIR simulation outcomes.

    Parameters
    ----------
    outcomes : list of float
        Final epidemic sizes from :func:`sir_simulation`.
    threshold : float
        Fraction of the population above which an outbreak is
        classified as a "large epidemic".

    Returns
    -------
    dict
        ``fraction_large``: fraction of runs that were large epidemics.
        ``avg_size_large``: average final size among large-epidemic runs
        (``None`` if there were none).
    """
    large = [o for o in outcomes if o > threshold]
    return {
        "fraction_large": len(large) / len(outcomes) if outcomes else 0.0,
        "avg_size_large": (sum(large) / len(large)) if large else None,
    }
