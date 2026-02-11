# 3. Use pytest for testing

**Date:** 2026-02-11

**Status:** Accepted

**Deciders:** DPB Agent (AI-assisted)

## Context and Problem Statement

We need a testing framework for unit and integration tests to ensure code quality and prevent regressions.

## Decision

Use pytest as the testing framework.

## Rationale

pytest is the de-facto standard for Python testing with powerful fixtures and plugins.

## Alternatives Considered

| Alternative | Reason Not Chosen |
|---|---|
| unittest | pytest has cleaner syntax and better fixture system |

## Consequences

- Tests follow framework conventions
- CI/CD pipeline runs tests on every commit
- Code coverage reports generated during builds

## Related

- **Files:** `tests`, `tests/__init__.py`, `tests/test_main.py`

