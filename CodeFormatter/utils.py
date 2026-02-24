# utils.py
"""
Module for providing utility functions for CodeFormatter project.
"""

def format_code(code: str, style: str = "PEP8") -> str:
    """
    Formats given code snippet according to specified style.

    :param code: The raw text of the code snippet to be formatted.
    :type code: str
    :param style: The coding style (e.g., PEP8).
    :type style: str
    :return: Formatted code as per specified style.
    :rtype: str
    """
    # Placeholder for actual formatting logic, e.g., using `black` or `isort`
    return f"Formatted {code} with {style}"

def supports_language(language: str) -> bool:
    """
    Checks if the utility supports a given programming language.

    :param language: Programming language to check support for.
    :type language: str
    :return: True if supported, False otherwise.
    :rtype: bool
    """
    return language in ["Python", "JavaScript"]