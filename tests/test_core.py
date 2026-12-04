import pytest

from my_library import __version__, greet


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_greet_default() -> None:
    assert greet() == "Hello, World!"


def test_greet_custom_name(default_name: str) -> None:
    assert greet(default_name) == "Hello, Ada!"


def test_greet_strips_whitespace() -> None:
    assert greet("  Grace  ") == "Hello, Grace!"


@pytest.mark.parametrize("invalid_name", ["", "   ", "\t\n"])
def test_greet_empty_raises_value_error(invalid_name: str) -> None:
    with pytest.raises(ValueError, match="name must not be empty"):
        greet(invalid_name)
