import importlib.util
from pathlib import Path

# Locate the palindrome.py file
file_path = (
    Path(__file__).resolve().parents[1]
    / "01_python_fundamentals"
    / "palindrome.py"
)

# Load the Python file
spec = importlib.util.spec_from_file_location(
    "palindrome", file_path
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

# Access the function
is_palindrome = module.is_palindrome


def test_valid_palindrome():
    assert is_palindrome("madam") is True


def test_invalid_palindrome():
    assert is_palindrome("python") is False


def test_uppercase_palindrome():
    assert is_palindrome("Madam") is True