"""Tests for multilayer_diffusion.network_builder."""
import networkx as nx


def test_contact_network_size(contact_graph):
    assert contact_graph.number_of_nodes() == 327
    assert contact_graph.number_of_edges() == 5818


def test_contact_network_is_undirected(contact_graph):
    assert not contact_graph.is_directed()


def test_contact_network_has_weights(contact_graph):
    for _, _, data in contact_graph.edges(data=True):
        assert "weight" in data
        assert data["weight"] > 0
        assert data["weight"] % 20 == 0  # multiple of the 20s sampling interval


def test_contact_network_has_class_attribute(contact_graph):
    classes = nx.get_node_attributes(contact_graph, "class")
    assert len(classes) == contact_graph.number_of_nodes()


def test_friendship_network_size(friendship_graph):
    assert friendship_graph.number_of_nodes() == 134
    assert friendship_graph.number_of_edges() == 406


def test_friendship_network_is_undirected(friendship_graph):
    assert not friendship_graph.is_directed()


def test_friendship_network_is_subset_of_contact_nodes(friendship_graph, contact_graph):
    assert set(friendship_graph.nodes()) <= set(contact_graph.nodes())


def test_friendship_network_symmetrization(friendship_df):
    """A one-directional tie i->j must still produce an undirected edge."""
    from multilayer_diffusion import network_builder
    G = network_builder.build_friendship_network(friendship_df)
    i, j = friendship_df.iloc[0]["i"], friendship_df.iloc[0]["j"]
    assert G.has_edge(i, j)
