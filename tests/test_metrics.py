"""Tests for multilayer_diffusion.metrics."""
import pytest
from multilayer_diffusion import metrics


def test_compute_metrics_contact_network(contact_graph):
    m = metrics.compute_metrics(contact_graph, "contact")
    assert m["nodes"] == 327
    assert m["edges"] == 5818
    assert m["diameter"] == 4
    assert m["avg_path"] == pytest.approx(2.16, abs=0.01)
    assert m["clustering"] == pytest.approx(0.5035, abs=0.001)
    assert m["gcc_fraction"] == 1.0  # contact network is fully connected


def test_compute_metrics_friendship_network(friendship_graph):
    m = metrics.compute_metrics(friendship_graph, "friendship")
    assert m["nodes"] == 134
    assert m["edges"] == 406
    assert m["diameter"] == 10
    assert m["gcc_fraction"] == pytest.approx(0.955, abs=0.01)


def test_get_centralities_shape(contact_graph):
    df = metrics.get_centralities(contact_graph)
    assert set(df.columns) == {"Degree", "Betweenness", "Closeness", "Eigenvector"}
    assert len(df) == contact_graph.number_of_nodes()
    assert (df["Degree"] >= 0).all() and (df["Degree"] <= 1).all()


def test_detect_communities_contact_network(contact_graph):
    communities, Q = metrics.detect_communities(contact_graph)
    assert len(communities) == 3
    assert Q == pytest.approx(0.649, abs=0.01)
    # every node should be assigned to exactly one community
    all_nodes = set().union(*communities)
    assert all_nodes == set(contact_graph.nodes())
