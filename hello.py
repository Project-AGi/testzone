"""Greet by name. Fix the bug so the test suite passes."""


def greet(name):
    name = name.strip()
    if not name:
        name = "stranger"
    return f"Hello, {name}!"
