# BankOCR – Agentic Software Development Lifecycle

## Project Overview

BankOCR is a Python application that recognizes bank account numbers
represented as OCR characters, validates them using the modulo-11
checksum algorithm, and generates annotated output files.

The project was developed as part of the course
**Agentic Software Development Lifecycle: Building a Software Factory**,
using AI-assisted software development, TDD/BDD, and CI/CD practices.

## Features

- Recognition of all ten digits (0–9).
- Preservation of leading zeros in bank account numbers.
- Recognition of illegible characters using the `?` placeholder.
- Bank account validation using the modulo-11 checksum.
- Classification of accounts as VALID, ERR, or ILL.
- Processing of multiple bank account entries.
- Generation of annotated output files.
- Detection of malformed input files.
- Command-line interface with error diagnostics.
- Portable execution using Docker.

## Technologies

- Python 3.12
- Docker
- pytest
- Git and GitHub
- GitHub Actions
- Kiro CLI
- Sphinx and MyST Parser
- PlantUML and arc42
- Pre-commit hooks

## Project Structure

```text
.
├── .github/workflows/    # CI/CD workflows
├── .kiro/agents/         # AI agent configurations
├── architecture/         # arc42 architecture documentation
├── docs/                 # Sphinx documentation
│   ├── architecture/
│   └── user-stories/
├── src/                  # Application source code
│   ├── parser.py
│   ├── validator.py
│   ├── processor.py
│   └── cli.py
├── tests/                # Automated tests
├── Dockerfile
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Git
- Docker with a running Docker daemon

No local Python installation is required when using Docker.

### Clone the Repository

```bash
git clone https://github.com/vasicka/agentic-sdlc-isidora-vasic.git
cd agentic-sdlc-isidora-vasic
```

### Build the Docker Image

```bash
docker build -t kata-tests .
```

### Run the Application

Create directories for input and output files:

```bash
mkdir -p data results
```

Create an OCR input file named `data/input.txt`.

For example, the following command generates an entry containing
nine zeros:

```bash
printf '%s\n' \
  ' _  _  _  _  _  _  _  _  _ ' \
  '| || || || || || || || || |' \
  '|_||_||_||_||_||_||_||_||_|' \
  '' > data/input.txt
```

Each account consists of three OCR rows and one empty separator line.
Each OCR row contains 27 characters representing nine digits.

Run the application:

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/results:/app/results" \
  kata-tests \
  python -m src.cli /app/data/input.txt /app/results/output.txt
```

Display the generated output:

```bash
cat results/output.txt
```

Expected output for the example:

```text
000000000
```

The application uses portable Docker volume mounts, without
machine-specific paths or dependencies on the host Python environment.

### Output Format

Valid accounts are written without an additional annotation.
Accounts with an invalid checksum are annotated with ERR.
Accounts containing illegible characters are annotated with ILL.

Example:

```text
000000000
000000001 ERR
00000000? ILL
```

## Software Architecture

The application consists of four main components:

- **Parser:** Recognizes OCR digits and produces account strings.
- **Validator:** Validates account strings and determines their status.
- **Processor:** Reads input files, validates their structure,
  coordinates parsing and validation, and writes output files.
- **CLI:** Provides the command-line entry point and error diagnostics.

The software architecture is documented using the arc42 template,
C4 diagrams, UML sequence diagrams, and Architecture Decision Records.

See the [Architecture documentation](docs/architecture/01-introduction-and-goals.md).

## Software Requirements

The project contains ten user stories organized into three domains:

- Parsing
- Validation
- Processing

Each domain includes acceptance criteria, scenarios, infrastructure
requirements, and architecture traceability.

See the [User Stories](docs/user-stories/README.md).

## Testing

Run the automated test suite inside Docker:

```bash
docker run --rm kata-tests
```

The test suite covers:

- OCR digit recognition.
- Leading zeros and illegible characters.
- Modulo-11 checksum validation.
- Input file processing.
- Output file generation.
- Malformed input handling.
- CLI argument validation and error handling.
- End-to-end application execution.

The latest local Docker test run completed with 51 passing tests
and one skipped Docker integration test.

The Docker integration test requires access to the Docker CLI.
The corresponding application execution is also verified through
the CI/CD smoke test.

## Continuous Integration and Delivery

The GitHub Actions CI pipeline performs the following steps:

1. Checks out the repository.
2. Builds the Docker image.
3. Executes the automated test suite.
4. Generates sample OCR input data.
5. Runs the BankOCR CLI using Docker volume mounts.
6. Verifies that the generated output file exists.
7. Compares the actual output against the expected results.

Pre-commit hooks provide additional code quality, formatting,
security, and commit message checks.

## AI-Assisted Development

The project uses Kiro CLI with specialized AI agents:

| Agent | Responsibility |
| --- | --- |
| Git Agent | Issues, branches, commits, and pull requests |
| Architecture Agent | arc42 documentation, diagrams, and architectural decisions |
| Requirements Agent | User stories, acceptance criteria, and traceability |
| CI/CD Agent | Docker configuration and automated pipelines |
| TDD/BDD Agent | Test-driven and behavior-driven development |

The implementation follows the RED–GREEN–REFACTOR methodology,
with incremental commits and reuse of existing functionality
where applicable.

## Course Progress

- [x] Module 1: Git Workflow Automation
- [x] Module 2: Software Architecture
- [x] Module 3: Software Requirements
- [x] Module 4: CI/CD
- [x] Module 5: TDD/BDD
- [x] Module 6: Final Integration

## Documentation

The project documentation is available on GitHub Pages:

[BankOCR Documentation](https://vasicka.github.io/agentic-sdlc-isidora-vasic/)

Project documentation is generated using Sphinx, MyST Parser,
and the Sphinx Wagtail theme.

It includes the project overview, all twelve arc42 architecture
chapters, and user stories for all three domains.

To build the documentation locally using Python 3.12:

```bash
python -m pip install -r docs/requirements.txt
cd docs
make html
```

The generated HTML documentation is available in:

```text
docs/_build/html/index.html
```

## Agent Harnesses

The course supports Kiro CLI, Pi, and OpenCode.

This repository uses Kiro CLI, with agent configurations stored
in `.kiro/agents/`.

For additional information, see the
[OpenCode harness guide](docs/opencode.md).

## Keeping the Repository Up to Date

The cohort repository receives fixes and new course materials.
Relevant updates should be incorporated using Git cherry-pick
instead of merging unrelated repository histories.

Fetch the latest course updates:

```bash
git fetch cohort
git log --oneline cohort/main -10
```

Apply selected updates on a dedicated branch while preserving
existing project work.

Do not push directly to main.

## License

This project is licensed under the MIT License.

## Author

Isidora Vasic
