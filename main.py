"""Command-line interface for the AI test case generator.

Usage:
    python main.py "As a user, I want to reset my password via email"
    python main.py --file examples/sample_requirement.txt --output my_tests.md
"""

import argparse
import sys

from dotenv import load_dotenv

from src.test_generator import generate_test_cases


def read_requirement(args: argparse.Namespace) -> str:
    """Get the requirement text from a file or directly from the command line."""
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            return f.read()
    if args.requirement:
        return args.requirement
    sys.exit("Error: provide a requirement as text or with --file. See --help.")


def main() -> None:
    load_dotenv()  # load ANTHROPIC_API_KEY from a .env file if present

    parser = argparse.ArgumentParser(
        description="Generate a QA test plan from a requirement using the Claude API."
    )
    parser.add_argument("requirement", nargs="?", help="The requirement or user story text.")
    parser.add_argument("--file", "-f", help="Path to a file containing the requirement.")
    parser.add_argument(
        "--output", "-o", default="test_cases.md", help="Where to save the result (default: test_cases.md)."
    )
    args = parser.parse_args()

    requirement = read_requirement(args)

    print("Generating test cases...")
    try:
        result = generate_test_cases(requirement)
    except Exception as e:  # noqa: BLE001 - surface a friendly message to the user
        sys.exit(f"Error generating test cases: {e}")

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(result)

    print(f"Done. Test plan written to {args.output}")


if __name__ == "__main__":
    main()
