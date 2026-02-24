"""
main.py
Project: CodeFormatter
Description: Automated code formatting tool
Features: Consistent formatting with popular styles like PEP8, Supports multiple programming languages

This file is part of: main.py, utils.py

Requirements:
- Clean, well-documented code
- Type hints throughout
- Error handling
- No external dependencies beyond stdlib where possible
"""

import os
from typing import List, Dict, Union

class CodeFormatter:
    """
    Class to handle the formatting of code with consistent styles.
    
    Attributes:
        supported_languages: A list of strings representing supported programming languages.
        style_options: Supported style options for each language.
    """

    def __init__(self) -> None:
        self.supported_languages = ["python", "javascript"]
        self.style_options = {
            "python": {"PEP8": True},
            "javascript": {"ESLint": True, "JSHint": False}
        }

    def format_code(self, language: str, code_snippet: str) -> Union[str, None]:
        """
        Formats a given code snippet with the specified style option for the given programming language.
        
        Args:
            language (str): The name of the programming language.
            code_snippet (str): The code to be formatted.
            
        Returns:
            Union[str, None]: The formatted code as a string or None if the language is not supported.
        """
        if language in self.supported_languages:
            style_option = input(f"Enter the style option for {language} (PEP8/ESLint/JSHint): ")
            if style_option.upper() in ["PEP8", "ESLINT", "JSHINT"]:
                formatted_code = f"{style_option}: {code_snippet}"
                return formatted_code
        return None

def main():
    """
    Entry point for the CodeFormatter tool.
    """
    code_formatter = CodeFormatter()
    
    supported_languages_input = input("Enter comma-separated list of supported languages: ").split(",")
    codes_to_format = ["example_function() {", "function exampleFunction() {}"]
    
    formatted_codes: Dict[str, str] = {}
    
    for lang in supported_languages_input:
        if lang.strip().lower() in code_formatter.supported_languages:
            for code in codes_to_format:
                result = code_formatter.format_code(lang.strip().lower(), code)
                if result is not None:
                    formatted_codes[result.split(": ")[0]] = result
    
    print("\nFormatted Codes:")
    for key, value in formatted_codes.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()