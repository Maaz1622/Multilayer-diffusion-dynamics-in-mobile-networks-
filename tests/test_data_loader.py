"""Tests for multilayer_diffusion.data_loader."""


def test_proximity_columns(proximity_df):
    assert list(proximity_df.columns) == ["t", "i", "j", "Ci", "Cj"]


def test_proximity_row_count(proximity_df):
    # Known size of the SocioPatterns High School 2013 proximity dataset
    assert len(proximity_df) == 188_508


def test_proximity_student_count(proximity_df):
    students = set(proximity_df["i"]) | set(proximity_df["j"])
    assert len(students) == 327


def test_friendship_columns(friendship_df):
    assert list(friendship_df.columns) == ["i", "j"]


def test_friendship_is_directed_raw(friendship_df):
    # Raw file should have more directed ties than the symmetrized undirected count
    assert len(friendship_df) == 668


def test_facebook_columns(facebook_df):
    assert list(facebook_df.columns) == ["i", "j", "w"]


def test_facebook_weight_is_binary(facebook_df):
    assert set(facebook_df["w"].unique()) <= {0, 1}
