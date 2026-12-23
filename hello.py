"""Greet by name. Fix the bug so the test suite passes."""


def greet(name):
    stripped = name.strip()
    if not stripped:
        return "Hello, stranger!"
    return f"Hello, {stripped}!"
