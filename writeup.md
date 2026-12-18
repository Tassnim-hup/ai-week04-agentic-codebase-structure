# Writeup — Structuring a Repo for Agents

Student: Tassnim ghellab — ID 2309115423

## What is in AGENTS.md, and why it is broadly available

`AGENTS.md` sits at the repository root, so every task loads it. It covers what
the service does, which files matter, how to install, run and test it, the
product boundaries, and the API contract (routes, status codes, JSON shapes).
The contract is what every change must keep stable, so it belongs in the
always-loaded file. Test conventions and step-by-step procedures are left out
on purpose, because they only matter for some tasks.

## The scoped instruction, and when it loads

The scoped instruction is `.claude/rules/tests.md`. Its `paths` frontmatter
matches `test_*.py` and `**/test_*.py`. It requires tests through the public
API, success and failure coverage, order-independent tests, and assertions on
behavior rather than internals. It should not load for every task: when I edit
`main.py`, test rules add noise without helping.

I used the tool's native path-scoped rule instead of `tests/AGENTS.md`. The
starter keeps `test_main.py` at the root, and moving it would have changed the
project layout for no gain.

## The reusable workflow

`.claude/skills/implement-feature/SKILL.md` encodes the feature procedure: read
the task and guidance, inspect the code and tests, state the expected behavior
and affected files, write failing tests first, make the smallest change, run
pytest, and summarize risks. Its `description` field tells the agent when to use
it, so it loads only for feature requests.

## Feature implemented

I chose task 2 from `docs/TASKS.md`, the click counter. A successful
`GET /<code>` increments a `clicks` column, and a new `GET /stats/<code>` returns
the URL and click count. Failed visits do not change any stats. Six new tests
cover: a new link starts at zero, each visit counts, other links are unaffected,
an unknown-code visit leaves existing counts unchanged, the stats endpoint
returns 404 for unknown codes, and the migration works on an old database. The
original three tests still pass, for nine in total.

The existing database needed a migration. `CREATE TABLE IF NOT EXISTS` does not
add columns to an existing table, so `init_db()` checks `PRAGMA table_info` and
adds `clicks` when it is missing. The migration test builds an old-schema
database in a temp folder, runs the init step twice, and checks that old rows
keep their data with `clicks = 0`.

Tests also run against a temp database. `conftest.py` sets `LINKS_DB_PATH`
before the app loads, so test runs never touch the developer's `links.db`.

## Tool mapping

| Artifact | Mechanism | Discovery |
|---|---|---|
| `AGENTS.md` | Repository instructions (agents.md convention) | Loaded at session start |
| `.claude/rules/tests.md` | Path-scoped rule | Loaded when a matching test file is touched |
| `implement-feature` skill | `SKILL.md` with name and description | Invoked when the description matches |

## Plan, implement, review

The plan stage was not a separate no-edit run. I formed the plan myself and then
edited, which does not meet the assignment's stage separation. The review stage
was a separate read-only agent that did not see my conclusions.

## What I learned

Stable facts (the API contract and boundaries) belong in the always-loaded file,
while procedures work better as reusable workflows. The biggest surprise was
the schema migration: an agent guide cannot fix code that assumes a fresh
database, so an agent must check existing state before changing it, just as a
human would.
