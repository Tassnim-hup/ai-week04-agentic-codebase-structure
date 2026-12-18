---
paths:
  - "test_*.py"
  - "**/test_*.py"
---

# Test conventions

These rules apply only when editing test files. They do not apply to `main.py`.

- Test through the public HTTP API with `fastapi.testclient.TestClient(app)`.
  Do not import or call private helpers such as `get_db` or `encode` from tests.
- Every behavior change needs at least one success test and one failure test
  (for example: 404 for an unknown code, 400 for a bad URL).
- Tests must be independent of execution order. Create the data a test needs
  inside that test. Do not rely on a code created by another test.
- Assert on observable behavior (status codes, JSON bodies, headers), not on
  database rows or internal implementation details.
- Name tests `test_<behavior>` so the failure message reads as a sentence.
