---
name: implement-feature
description: Implement one small feature in the link shortener using a test-first, minimal-change workflow. Use when the user asks to add or change a feature or task from docs/TASKS.md.
---

# Implement a feature in the link shortener

Follow these steps in order. Do not skip the failing test.

1. **Read the task and guidance.** Read the task in `docs/TASKS.md` (or the
   user's request) and `AGENTS.md`. Note the API contract section.
2. **Inspect related code and tests.** Read `main.py` and `test_main.py`
   around the area you will change.
3. **State the plan.** Write the expected behavior in plain words, list the
   files you will touch, and list the success and failure cases. Stop here and
   wait for approval if the user asked for a plan only.
4. **Add failing tests first.** Add tests in `test_main.py` through the public
   API. Follow `.claude/rules/tests.md`. Run `pytest` and confirm the new
   tests fail for the right reason.
5. **Implement the smallest change.** Edit `main.py` only as much as needed to
   make the new tests pass. Keep existing routes and responses unchanged.
6. **Run pytest.** All tests, old and new, must pass. If something breaks,
   fix the cause and do not weaken the test.
7. **Summarize.** Report the files changed, the behavior added, the tests added,
   and any remaining risks (for example: schema migration, concurrency).
