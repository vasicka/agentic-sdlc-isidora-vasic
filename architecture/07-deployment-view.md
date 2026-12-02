# 7. Deployment View

This chapter describes where and how BankOCR runs. The system supports
both Docker-based test execution and CLI application execution.

---

## 7.1 Deployment Topology

BankOCR runs as a single local CLI application. There is nothing to
provision, configure, or operate beyond Docker and the presence of
an input file on the local file system.

![Deployment Diagram](./diagrams/deployment.svg)

> Source: [`architecture/diagrams/deployment.puml`](./diagrams/deployment.puml)

| Element | Description |
|---------|-------------|
| **Developer / User Machine** | Desktop or laptop with Docker installed |
| **Docker** | Container runtime; no Python or virtual environment required on the host |
| **BankOCR CLI** | Python application executed using `python -m src.cli` inside Docker |
| **Input File** | Plain-text file provided through a Docker volume mount |
| **Output File** | Plain-text file written by the application and accessible on the host through a Docker volume mount |

---

## 7.2 Docker Test Execution

BankOCR supports Docker-based test execution without requiring Python
or a virtual environment on the host machine.

Build the Docker image from the repository root:

```bash
docker build -t kata-tests .
```

Run the automated tests:

```bash
docker run --rm kata-tests
```

The Dockerfile copies `src/`, `tests/`, and `requirements.txt` into
the image and runs `pytest tests/ -v --tb=short` by default.

The latest local Docker test execution completed with 51 passing
tests and one skipped Docker integration test.

---

## 7.3 Application Execution (Module 6)

The BankOCR CLI entry point is implemented in `src/cli.py`.

The application:

- Accepts input and output file paths as command-line arguments.
- Supports portable Docker volume mounts.
- Preserves output files on the host after the container exits.
- Requires no host Python or virtual environment.
- Requires no machine-specific paths or external services.
- Provides error diagnostics and appropriate exit codes.

Create the input and output directories from the repository root:

```bash
mkdir -p data results
```

Place a valid OCR input file in `data/input.txt`.

Execute the application:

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

Docker-based application execution and output persistence have been
verified locally using VALID, ERR, and ILL account examples.

The CI pipeline also includes a Docker CLI smoke test that verifies
application execution and compares the generated output against
the expected results.

The deployment is designed to support execution from a fresh
repository clone on another computer with Docker installed.
Independent fresh-clone verification has not been performed.

---

## 7.4 Deployment Constraints

| Constraint | Detail |
|-----------|--------|
| Python >= 3.12 required | The application uses only the standard library at runtime (TC-1, TC-3) |
| Docker execution | No host Python or virtual environment required (TC-5) |
| Plain-text file I/O | Input and output files must be accessible through mounted volumes during Docker execution (TC-4) |
| No external services | BankOCR does not call external APIs, databases, or message queues (TC-3, TC-4) |
| Test-time dependency only | pytest is required only for running tests (TC-5) |

---

## 7.5 Development and Test Environment

During development, tests are written and executed using pytest
(or unittest), with pytest being the default test framework for
Docker and CI workflows (TC-5).

The pre-commit hook generates PlantUML SVGs from staged `.puml`
files using a locally installed PlantUML JAR.
