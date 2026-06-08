"""Core logic for generating test cases from a requirement using the Claude API."""

import os

import anthropic

# The model to use. Sonnet gives a strong balance of quality and cost for this task.
MODEL = "claude-sonnet-4-6"

# This prompt is the heart of the tool. It tells Claude to behave like a senior QA
# engineer and to return a consistently structured test plan plus a Gherkin feature file.
PROMPT_TEMPLATE = """You are a senior QA engineer. Given a software requirement or user story, \
produce a thorough, well-organized test plan.

Requirement:
\"\"\"
{requirement}
\"\"\"

Return your answer in Markdown with exactly these sections:

## Summary
A 1-2 sentence restatement of what is being tested.

## Test Cases
A Markdown table with columns: ID | Title | Type | Priority | Preconditions | Steps | Expected Result.
- Cover these types: Positive (happy path), Negative, Edge / Boundary, and where relevant Security and Usability.
- Use IDs like TC-01, TC-02, ...
- Keep steps concise but complete enough to execute.

## Gherkin Feature
A single ```gherkin code block containing a Feature with multiple Scenarios that cover the most important cases above.

Be specific to the requirement. Do not invent functionality that isn't implied. \
If the requirement is ambiguous, note the assumptions you made in the Summary section."""


def build_prompt(requirement: str) -> str:
    """Insert the requirement into the prompt template."""
    return PROMPT_TEMPLATE.format(requirement=requirement.strip())


def generate_test_cases(requirement: str, model: str = MODEL, max_tokens: int = 4000) -> str:
    """Call the Claude API and return the generated test plan as Markdown text."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key, "
            "or export it in your shell."
        )

    # The SDK automatically reads ANTHROPIC_API_KEY from the environment.
    client = anthropic.Anthropic()

    message = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": build_prompt(requirement)}],
    )

    # The response content is a list of blocks; join the text from each.
    return "".join(block.text for block in message.content if block.type == "text")
