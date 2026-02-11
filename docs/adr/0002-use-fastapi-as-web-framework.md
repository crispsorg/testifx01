# 2. Use FastAPI as web framework

**Date:** 2026-02-11

**Status:** Accepted

**Deciders:** DPB Agent (AI-assisted)

## Context and Problem Statement

We need a Python web framework for building a REST API with automatic documentation.

## Decision

Use FastAPI as the web framework for the REST API.

## Rationale

FastAPI provides automatic OpenAPI documentation, async support, Pydantic validation, and excellent performance. It's the modern standard for Python APIs.

## Alternatives Considered

| Alternative | Reason Not Chosen |
|---|---|
| Flask | FastAPI provides automatic OpenAPI docs and request validation |
| Django REST Framework | FastAPI is more lightweight and async-native |

## Consequences

- API follows framework conventions and patterns
- Route definitions use framework-specific syntax
- Middleware pipeline follows framework architecture

## Related

- **Files:** `app`, `app/__init__.py`, `app/main.py`

