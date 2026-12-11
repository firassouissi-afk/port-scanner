"""Tests for port range validation and loopback restriction."""

import pytest

from main import parse_ports


def test_parse_single_and_range():
    """Port input expands to an inclusive sequence."""
    assert parse_ports("80") == [80]
    assert parse_ports("8000-8002") == [8000, 8001, 8002]


@pytest.mark.parametrize("spec", ["0", "65536", "10-1", "x", "1-20000"])
def test_invalid_ranges_are_rejected(spec):
    """Invalid or excessive ranges do not start a scan."""
    with pytest.raises(ValueError):
        parse_ports(spec)
