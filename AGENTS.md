# AGENTS.md

## What this is
A small link shortener service built with FastAPI and SQLite. It turns a long
`http(s)://` URL into a short base62 code and redirects visitors of that code to
the original URL. It also counts visits per link.

## Important files
- `main.py` — the whole application: the database helpers, `POST /shorten`,
  `GET /stats/{code}`, and `GET /{code}` (redirect).
- `test_main.py` — the pytest suite. It uses `fastapi.testclient` against `app`.
- `docs/TASKS.md` — optional feature ideas. Pick one only when asked to.
- `links.db` — SQLite file created at runtime next to `main.py`. Do not commit it.
  Set `LINKS_DB_PATH` to use another file. `conftest.py` sets it to a temp file for tests.
- `conftest.py` — test setup only. It isolates the test database.
- `requirements.txt` — runtime and test dependencies.

## Setup, run, test
```bash
pip install -r requirements.txt
pytest                                  # all tests must pass
uvicorn main:app --reload               # http://localhost:8000, docs at /docs
```

## API contract (keep stable)
- `POST /shorten` with `{"url": "..."}` → `{"code": str, "short_url": "/<code>"}`.
  Non-http(s) URLs return 400.
- `GET /<code>` → 307 redirect to the stored URL and increments its click count.
  Unknown code → 404.
- `GET /stats/<code>` → `{"url": str, "clicks": int}`. Unknown code → 404.
- Schema: `init_db()` adds the `clicks` column to databases created before it existed.
  Any schema change must keep this migration working.

## Product boundaries
- In scope: shortening URLs, redirecting, simple per-link stats, small
  correctness and validation fixes.
- Out of scope: user accounts, authentication, rate limiting, analytics beyond
  a click count, a frontend UI, multi-database support, and background jobs.
  Ask before adding any of these.
- Keep dependencies minimal. Do not add a new package without a clear reason.

## Change workflow: understand → test → implement → verify
1. **Understand**: read the relevant code and tests, and state the expected
   behavior and the files you will touch.
2. **Test**: add a failing test that describes the behavior, including a failure case.
3. **Implement**: make the smallest change that makes the test pass.
4. **Verify**: run `pytest`, confirm the original tests still pass, and summarize
   the change and any remaining risks.

Use the `implement-feature` skill in `.claude/skills/` for a feature change.
Test-specific conventions are in `.claude/rules/tests.md`.
