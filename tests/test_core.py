import pytest

from hello_world import greet


def test_greet_defaults_to_world():
    assert greet() == "Hello, World!"


def test_greet_uses_provided_name():
    assert greet("Codex") == "Hello, Codex!"


def test_greet_strips_whitespace():
    assert greet("  Open Source  ") == "Hello, Open Source!"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("   ")
