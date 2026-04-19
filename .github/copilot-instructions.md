If a question includes Microsoft product, service or technology, use the Microsoft Learn Docs MCP Server to search first. If you find a relevant document, include the link to that document in your answer.

This is a Python FastAPI project. Follow these best practices when generating or modifying code:

Python code quality:
- Follow PEP 8 style guidance: readable code, clear naming, consistent formatting, grouped imports, avoid wildcard imports.
- Use 4-space indentation, avoid mixed tabs/spaces, and keep code straightforward and explicit.
- Add type hints for public functions and key internal functions when practical.
- Compare to None using `is None` / `is not None`.
- Prefer specific exception handling; avoid bare `except:`.
- Keep functions focused and small; extract helpers for complex logic.

Docstrings and comments:
- Use PEP 257 docstrings for public modules, classes, functions, and API handlers.
- Write one-line summary first, then details only when needed.
- Keep comments accurate and non-obvious; avoid stating what code already shows.

FastAPI conventions:
- Use Pydantic models for request/response schemas instead of untyped dictionaries.
- Validate inputs at boundaries and return meaningful HTTP status codes and error messages.
- Keep routers thin: move business logic to dedicated modules/functions.
- Prefer dependency injection (`Depends`) for shared concerns.
- Be explicit with media/content-type handling for upload endpoints.

Testing and reliability:
- Use pytest for tests, with clear names and deterministic behavior.
- Add/maintain tests for bug fixes and critical API flows.
- Cover failure paths, not only happy paths.

Project and runtime practices:
- Keep dependencies minimal and pinned/compatible in project dependency files.
- Use environment variables for configuration; avoid hardcoded secrets/paths.
- For Docker/OpenShift changes, preserve non-root and random UID compatibility.
- Keep model/cache behavior explicit and reproducible for air-gapped builds.

Reference sources used:
- PEP 8: https://peps.python.org/pep-0008/
- PEP 257: https://peps.python.org/pep-0257/
- FastAPI docs: https://fastapi.tiangolo.com/tutorial/
- pytest good practices: https://docs.pytest.org/en/stable/explanation/goodpractices.html
