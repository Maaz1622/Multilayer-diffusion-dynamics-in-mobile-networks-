"""Tests for multilayer_diffusion.robustness."""
import pytest
from multilayer_diffusion import robustness


def test_targeted_curve_starts_at_one(contact_graph):
    curve = robustness.resilience_simulation(contact_graph, mode="targeted", n_steps=10)
    assert curve[0] == 1.0


def test_targeted_curve_is_non_increasing(contact_graph):
    curve = robustness.resilience_simulation(contact_graph, mode="targeted", n_steps=30)
    assert all(curve[i] >= curve[i + 1] - 1e-9 for i in range(len(curve) - 1))


def test_random_curve_starts_at_one(contact_graph):
    curve = robustness.resilience_simulation(contact_graph, mode="random", n_steps=10, n_trials=5, seed=1)
    assert curve[0] == pytest.approx(1.0)


def test_targeted_attack_more_damaging_than_random_on_hub_network(contact_graph):
    """On a heterogeneous-degree network, removing hubs first should fragment
    the giant component faster than random removal (Table 3 in the report)."""
    n_steps = 20
    targeted = robustness.resilience_simulation(contact_graph, mode="targeted", n_steps=n_steps)
    random_curve = robustness.resilience_simulation(
        contact_graph, mode="random", n_steps=n_steps, n_trials=10, seed=1
    )
    assert targeted[-1] <= random_curve[-1] + 0.05


def test_invalid_mode_raises(contact_graph):
    with pytest.raises(ValueError):
        robustness.resilience_simulation(contact_graph, mode="not_a_mode")
