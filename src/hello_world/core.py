"""Core greeting helpers."""


def greet(name: str = "World") -> str:
    """Return a friendly greeting.

    Args:
        name: The person or group to greet.

    Returns:
        A greeting sentence.

    Raises:
        ValueError: If the provided name is empty or whitespace only.
    """
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")

    return f"Hello, {cleaned_name}!"
