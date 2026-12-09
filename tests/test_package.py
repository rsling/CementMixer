"""Unit tests for the top-level :mod:`cementmixer` package."""

from importlib.metadata import version

import cementmixer


def test_version_matches_distribution() -> None:
    """``__version__`` is the version of the installed distribution."""
    assert cementmixer.__version__ == version("CementMixer")
