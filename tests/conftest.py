import pytest


@pytest.fixture
def default_name() -> str:
    """Provide a sample name for greeting tests."""
    return "Ada"
