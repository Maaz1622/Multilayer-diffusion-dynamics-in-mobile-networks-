"""
data_loader.py
==============

Functions to load the raw SocioPatterns High School 2013 data files
(proximity contacts, friendship survey, Facebook pairs) into pandas
DataFrames.

All three source files are whitespace-separated, headerless, gzip-compressed
text files as distributed by the SocioPatterns collaboration:
http://www.sociopatterns.org/datasets/high-school-contact-and-friendship-networks/
"""

from __future__ import annotations
import pandas as pd


def load_proximity(path: str) -> pd.DataFrame:
    """Load the face-to-face proximity contact events.

    Parameters
    ----------
    path : str
        Path to ``HighSchool2013_proximity_net_csv.gz``.

    Returns
    -------
    pd.DataFrame
        Columns: ``t`` (unix timestamp, 20s resolution), ``i``, ``j``
        (student IDs in contact), ``Ci``, ``Cj`` (class labels of i and j).
    """
    return pd.read_csv(
        path, compression="gzip", sep=" ", header=None,
        names=["t", "i", "j", "Ci", "Cj"],
    )


def load_friendship(path: str) -> pd.DataFrame:
    """Load the self-reported directed friendship survey data.

    Parameters
    ----------
    path : str
        Path to ``HighSchool2013_friendship_network_csv.gz``.

    Returns
    -------
    pd.DataFrame
        Columns: ``i`` (student who named a friend), ``j`` (named friend).
        Directed: a row (i, j) means "i reported j as a friend".
    """
    return pd.read_csv(
        path, compression="gzip", sep=" ", header=None, names=["i", "j"],
    )


def load_facebook_pairs(path: str) -> pd.DataFrame:
    """Load the Facebook known-pairs data.

    Parameters
    ----------
    path : str
        Path to ``HighSchool2013_facebook_known_pairs_csv.gz``.

    Returns
    -------
    pd.DataFrame
        Columns: ``i``, ``j`` (student pair), ``w`` (1 if Facebook friends,
        0 otherwise).
    """
    return pd.read_csv(
        path, compression="gzip", sep=" ", header=None, names=["i", "j", "w"],
    )


def load_all(data_dir: str = ".") -> dict[str, pd.DataFrame]:
    """Convenience loader for all three data files at once.

    Parameters
    ----------
    data_dir : str
        Directory containing the three ``HighSchool2013_*_csv.gz`` files.

    Returns
    -------
    dict
        Keys: ``"proximity"``, ``"friendship"``, ``"facebook"``.
    """
    import os
    return {
        "proximity": load_proximity(os.path.join(data_dir, "HighSchool2013_proximity_net_csv.gz")),
        "friendship": load_friendship(os.path.join(data_dir, "HighSchool2013_friendship_network_csv.gz")),
        "facebook": load_facebook_pairs(os.path.join(data_dir, "HighSchool2013_facebook_known_pairs_csv.gz")),
    }
