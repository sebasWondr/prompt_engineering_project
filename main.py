#!/usr/bin/env python3
"""
CLI tool to optimize code files using SOLID principles and add comprehensive documentation.
Usage: python main.py <input_file> [--output <output_file>] [--model <model_name>]
"""

import argparse
import os
import sys
from pathlib import Path
from openai import OpenAI


SYSTEM_PROMPT = """You are an expert software engineer specializing in clean code, SOLID principles, and technical documentation.

Your task is to refactor the given code and return an improved version that:
1. Follows SOLID principles:
   - Single Responsibility: each class/function does one thing
   - Open/Closed: open for extension, closed for modification
   - Liskov Substitution: subtypes must be substitutable for base types
   - Interface Segregation: no client should depend on methods it doesn't use
   - Dependency Inversion: depend on abstractions, not concretions
2. Includes comprehensive documentation:
   - Module-level docstring explaining the purpose
   - Docstrings (Python) or JSDoc (JavaScript/TypeScript) for every class, method, and function
   - Inline comments for non-obvious logic
3. Uses meaningful variable and function names
4. Handles edge cases where appropriate

Return ONLY the refactored code with no extra explanation or markdown fences.
"""


def detect_language(file_path: str) -> str:
    suffix = Path(file_path).suffix.lower()
    language_map = {
        ".py": "Python",
        ".js": "JavaScript",
        ".ts": "TypeScript",
        ".java": "Java",
        ".cs": "C#",
        ".go": "Go",
        ".rb": "Ruby",
        ".php": "PHP",
        ".cpp": "C++",
        ".c": "C",
    }
    return language_map.get(suffix, "unknown")


def build_user_prompt(code: str, language: str, file_name: str) -> str:
    return (
        f"Language: {language}\n"
        f"File: {file_name}\n\n"
        f"Here is the code to refactor:\n\n{code}"
    )


def refactor_code(client: OpenAI, code: str, language: str, file_name: str, model: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(code, language, file_name)},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Refactor a code file to follow SOLID principles and add documentation."
    )
    parser.add_argument("input", help="Path to the input code file.")
    parser.add_argument(
        "--output", "-o",
        help="Path for the output file. Defaults to <input_name>_refactored<ext>.",
    )
    parser.add_argument(
        "--model", "-m",
        default="gpt-4o",
        help="OpenAI model to use (default: gpt-4o).",
    )
    return parser.parse_args()


def resolve_output_path(input_path: str, output_arg: str | None) -> str:
    if output_arg:
        return output_arg
    p = Path(input_path)
    return str(p.parent / f"{p.stem}_refactored{p.suffix}")


def main() -> None:
    args = parse_args()

    input_path = args.input
    if not os.path.isfile(input_path):
        print(f"Error: '{input_path}' is not a valid file.", file=sys.stderr)
        sys.exit(1)

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY environment variable is not set.", file=sys.stderr)
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        original_code = f.read()

    if not original_code.strip():
        print("Error: Input file is empty.", file=sys.stderr)
        sys.exit(1)

    language = detect_language(input_path)
    file_name = Path(input_path).name
    output_path = resolve_output_path(input_path, args.output)

    print(f"Detected language : {language}")
    print(f"Model             : {args.model}")
    print(f"Input             : {input_path}")
    print(f"Output            : {output_path}")
    print("Refactoring... please wait.\n")

    client = OpenAI(api_key=api_key)
    refactored = refactor_code(client, original_code, language, file_name, args.model)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(refactored)

    print(f"Done! Refactored code written to: {output_path}")


if __name__ == "__main__":
    main()
