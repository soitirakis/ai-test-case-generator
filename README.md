# AI Test Case Generator

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Claude API](https://img.shields.io/badge/AI-Claude%20API-purple)

A command-line tool that turns a plain-language requirement or user story into a structured QA test plan — positive, negative, and edge cases — plus a ready-to-use Gherkin `.feature` file. It uses Anthropic's Claude API to do the reasoning a QA engineer would do when designing tests.

## Why this project

Writing thorough test cases from requirements is time-consuming and easy to do incompletely. This tool acts as a first-pass test designer: you review and refine its output instead of starting from a blank page. It demonstrates:

- **Practical AI integration** — calling an LLM API from Python, not just chatting with one.
- **Prompt engineering** — a carefully structured prompt that produces consistent, usable output.
- **QA domain knowledge** — the output follows real test-design categories (positive, negative, boundary, security).
- **Clean Python** — separated concerns, a CLI, configuration via environment variables, and no secrets in the repo.

## Example

Input (a user story):

> As a registered user, I want to reset my password via an email link...

Output (`test_cases.md`): a summary, a test-case table with IDs, types, priorities, steps, and expected results, and a Gherkin feature file you can drop into a BDD suite.

A full sample requirement is included in `examples/sample_requirement.txt`.

## Setup

**1. Clone and install dependencies**

```bash
git clone https://github.com/YOUR-USERNAME/ai-test-case-generator.git
cd ai-test-case-generator
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**2. Add your API key**

This tool uses the Anthropic API, which is billed separately from a Claude Pro/Max subscription. Create a key at [console.anthropic.com](https://console.anthropic.com) and add a small amount of credit (a few dollars covers a lot of runs).

```bash
cp .env.example .env
# then edit .env and paste your key
```

## Usage

```bash
# Pass a requirement directly
python main.py "As a user, I want to reset my password via an email link"

# Or read it from a file, and choose the output path
python main.py --file examples/sample_requirement.txt --output password_reset_tests.md
```

The generated test plan is written to `test_cases.md` by default.

## How it works

`main.py` handles the command line and file I/O. `src/test_generator.py` builds the prompt and calls the Claude API. The prompt instructs the model to act as a senior QA engineer and return a fixed structure (summary, test-case table, Gherkin block), which keeps the output consistent across different requirements.

## Possible next steps

- Generate runnable Selenium or pytest stubs alongside the test cases.
- Add a simple web UI (e.g. Streamlit) so non-technical users can paste a requirement.
- Accept a whole requirements document and split it into multiple feature files.
- Export the test-case table to CSV for import into a test management tool.
