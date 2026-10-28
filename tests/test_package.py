"""Tests for the lazily-imported top-level package."""

import pytest

import songchain


def test_exports_load_on_first_use():
    assert songchain.Chain.__name__ == "Chain"
    assert "Chain" in dir(songchain)


def test_unknown_attribute_raises():
    with pytest.raises(AttributeError, match="no attribute 'Nope'"):
        songchain.Nope
