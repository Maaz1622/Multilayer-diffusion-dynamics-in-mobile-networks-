"""Tests for multilayer_diffusion.epidemic."""
import networkx as nx
from multilayer_diffusion import epidemic


def test_sir_outcomes_are_fractions(contact_graph):
    outcomes = epidemic.sir_simulation(contact_graph, beta_over_mu=500, mu=0.1, n_runs=10, seed=42)
    assert len(outcomes) == 10
    assert all(0.0 <= o <= 1.0 for o in outcomes)


def test_sir_reproducible_with_seed(contact_graph):
    a = epidemic.sir_simulation(contact_graph, beta_over_mu=500, mu=0.1, n_runs=5, seed=7)
    b = epidemic.sir_simulation(contact_graph, beta_over_mu=500, mu=0.1, n_runs=5, seed=7)
    assert a == b


def test_higher_beta_gives_larger_epidemics_on_average(contact_graph):
    low = epidemic.sir_simulation(contact_graph, beta_over_mu=20, mu=0.1, n_runs=40, seed=1)
    high = epidemic.sir_simulation(contact_graph, beta_over_mu=2000, mu=0.1, n_runs=40, seed=1)
    assert sum(high) / len(high) >= sum(low) / len(low)


def test_epidemic_summary_thresholding():
    outcomes = [0.05, 0.1, 0.3, 0.5, 0.9]
    summary = epidemic.epidemic_summary(outcomes, threshold=0.2)
    assert summary["fraction_large"] == 3 / 5
    assert abs(summary["avg_size_large"] - (0.3 + 0.5 + 0.9) / 3) < 1e-9


def test_epidemic_summary_no_large_outbreaks():
    summary = epidemic.epidemic_summary([0.01, 0.02], threshold=0.2)
    assert summary["fraction_large"] == 0.0
    assert summary["avg_size_large"] is None


def test_single_edge_network_infection_reaches_neighbor():
    G = nx.Graph()
    G.add_edge(1, 2, weight=100)
    outcomes = epidemic.sir_simulation(G, beta_over_mu=100000, mu=0.01, n_runs=20, seed=3)
    # with overwhelming beta and tiny mu, infection should reach both nodes almost always
    assert sum(o == 1.0 for o in outcomes) >= 18
