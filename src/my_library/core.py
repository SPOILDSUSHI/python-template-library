"""Core module for my_library."""


def greet(name: str = "World") -> str:
    """Return a greeting for the given name.

    Args:
        name: Name of the recipient to greet. Defaults to ``"World"``.

    Returns:
        A formatted greeting string.

    Raises:
        ValueError: If ``name`` is empty or contains only whitespace.
    """
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"
