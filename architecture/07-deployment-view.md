# 7. Deployment View

This chapter describes where and how BankOCR runs. The system supports Docker-based test execution today, with planned CLI application execution in Module 6.

---

## 7.1 Deployment Topology

BankOCR runs as a single local CLI application. There is nothing to provision, configure, or operate beyond Docker (for containerized execution) and the presence of an input file on the local file system.

![Deployment Diagram](./diagrams/deployment.svg)

> Source: [`architecture/diagrams/deployment.puml`](./diagrams/deployment.puml)

| Element | Description |
|---------|-------------|
| **Developer / User Machine** | Any desktop or laptop running Linux, macOS, or Windows |
| **Docker** | Container runtime; no Python or virtual environment required on the host |
| **BankOCR CLI** | The single Python application (Docker entry point currently runs tests; CLI execution planned in Module 6) |
| **Input File** | Plain-text file on the local file system; provided by the User before invocation or mounted as a volume |
| **Output File** | Plain-text file written to the local file system by the application on completion; accessible on the host via volume mounts |

---

## 7.2 Current Deployment Steps (Docker Test Execution)

BankOCR currently supports Docker-based test execution. This requires no Python or virtual environment on the host machine.

1. Build the Docker image from the repository root:
   `docker build -t kata-tests .`
2. Run tests in a container:
   `docker run --rm kata-tests`

The Dockerfile copies `src/`, `tests/`, and `requirements.txt` into the image and runs `pytest tests/ -v --tb=short` by default.

---

## 7.3 Planned Application Execution (Module 6)

The BankOCR CLI entry point (to be implemented in Module 6) will enable actual application execution. When implemented, it will:

- Accept input and output file paths as command-line arguments
- Support portable volume mounts using repository-relative host paths (e.g., `./input:/app/input`)
- Be buildable and executable from a fresh repository clone on another computer with Docker installed
- Support portable volume mounts for both input and output directories
- Ensure output files remain accessible on the host after the container exits
- Require no host Python, virtual environment, machine-specific paths, or untracked files

---

## 7.4 Deployment Constraints

| Constraint | Detail |
|-----------|--------|
| Python ≥ 3.12 required | The application uses only the standard library; no additional packages need to be installed at runtime (TC-1, TC-3) |
| Docker execution only (test currently) | No host Python or virtual environment required; all dependencies are in the Docker image (TC-5) |
| Plain-text file I/O | Input and output files must be accessible on the local file system or mounted volumes (TC-4) |
| No external services | BankOCR does not call any external APIs, databases, or message queues (TC-3, TC-4) |
| Test-time dependency only | pytest is required only for running tests; it is not needed for application runtime (TC-5) |

---

## 7.5 Development and Test Environment

During development, tests are written and executed using pytest (or unittest), with pytest being the default test framework for Docker and CI workflows (TC-5). The pre-commit hook generates PlantUML SVGs from staged `.puml` files using a locally installed PlantUML JAR.
