"""Shared pytest fixtures for the test suite."""
import os
import sys
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from multilayer_diffusion import data_loader, network_builder

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


@pytest.fixture(scope="session")
def proximity_df():
    return data_loader.load_proximity(
        os.path.join(DATA_DIR, "HighSchool2013_proximity_net_csv.gz")
    )


@pytest.fixture(scope="session")
def friendship_df():
    return data_loader.load_friendship(
        os.path.join(DATA_DIR, "HighSchool2013_friendship_network_csv.gz")
    )


@pytest.fixture(scope="session")
def facebook_df():
    return data_loader.load_facebook_pairs(
        os.path.join(DATA_DIR, "HighSchool2013_facebook_known_pairs_csv.gz")
    )


@pytest.fixture(scope="session")
def contact_graph(proximity_df):
    return network_builder.build_contact_network(proximity_df)


@pytest.fixture(scope="session")
def friendship_graph(friendship_df, contact_graph):
    return network_builder.build_friendship_network(
        friendship_df, restrict_to=set(contact_graph.nodes())
    )
