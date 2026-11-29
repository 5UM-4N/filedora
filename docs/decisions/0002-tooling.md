# 0002. Python tooling: uv, hatchling, Ruff, mypy, pytest

Date: 2026-11-29 · Status: accepted

## Context

The project needs a way to manage dependencies with a lock file, build the package, and run
linting, type checking and tests the same way locally and in CI.

## Decision

- **uv** manages the virtual environment, dependencies and the `uv.lock` lock file, and installs
  Python versions in CI.
- **hatchling** is the build backend, with a `src/` layout.
- **Ruff** for linting and formatting, **mypy** in strict mode, and **pytest**.
- CI tests Python 3.12 (the minimum) and 3.15 (the newest that all dependencies support) on
  Windows and Linux.

## Consequences

- Development and CI dependencies are locked exactly. The published package keeps compatible
  version ranges, so it doesn't conflict with other software.
- Contributors need to install uv. It is a single binary and installs Python for them if needed.
- Alternatives considered: pip-tools (more pieces to wire together) and Poetry (its own
  configuration format and slower resolver).
