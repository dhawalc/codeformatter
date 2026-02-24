import pytest
from CodeFormatter.utils import format_code, supports_language
from CodeFormatter.cli import CodeFormatterCLI


def test_format_code_basic():
    """Test that format_code returns a formatted string."""
    result = format_code("print('Hello, World!')")
    assert "Formatted" in result
    assert "print('Hello, World!')" in result


def test_format_code_with_style():
    """Test that format_code respects the style parameter."""
    result = format_code("print('Hello')", style="PEP8")
    assert "PEP8" in result


def test_supports_language_python():
    """Test that Python is a supported language."""
    assert supports_language("Python") is True


def test_supports_language_javascript():
    """Test that JavaScript is a supported language."""
    assert supports_language("JavaScript") is True


def test_supports_language_unsupported():
    """Test that an unsupported language returns False."""
    assert supports_language("Cobol") is False


def test_cli_format_file(tmp_path):
    """Test that the CLI format_file method works without errors."""
    test_file = tmp_path / "test.py"
    test_file.write_text("print('hello')\n")

    cli = CodeFormatterCLI()
    cli.format_file(str(test_file))

    # File should still be readable after formatting
    content = test_file.read_text()
    assert "print" in content


def test_cli_lint_file(tmp_path):
    """Test that the CLI lint_file method works without errors."""
    test_file = tmp_path / "test.py"
    test_file.write_text("print('hello')\n")

    cli = CodeFormatterCLI()
    # Should not raise
    cli.lint_file(str(test_file))
