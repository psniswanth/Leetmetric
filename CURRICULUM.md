# LeetMetric — learning curriculum

Built around the VIT placement roadmap's Project 1 goal: **live URL + repo by 11 Apr 2027**, built over ~16 weeks alongside NeetCode 150 and semester coursework.

Each checkpoint has: **Goal → Learn → Do → Prove (spoken, in your own words)**. You must pass "Prove" before moving on. The mentor writes no implementation code; the mentor reviews, questions, and unblocks.

## Phase 0 — Tooling & environment

| Checkpoint | Goal | Learn |
|---|---|---|
| 0.1 Repo & venv | Create a GitHub repo with `git init`, a `.gitignore`, and a Python venv; commit and push. | `git init/add/commit/push`, `.gitignore` (`.venv/`, `__pycache__/`, `.env`), `python -m venv .venv` |
| 0.2 Install & run Python | Install `fastapi`, `uvicorn`, `httpx`, `pytest`, `pytest-asyncio`, `jinja2` with a `requirements.txt`; understand `import` vs `pip install` vs `uvicorn`. | `pip install -r`, why `uvicorn app.main:app --reload` works |
| 0.3 First route | A FastAPI app with `GET /` returning `{"message": "hello"}`; open `/docs`. | ASGI, routes, JSON responses, auto docs |
| 0.4 Deploy hello | Push to GitHub, create a Render web service pointing at your repo; get a public URL for `/`. | Render build command `pip install -r requirements.txt`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT` |

## Phase 1 — Python & HTTP fundamentals (needed before the real work)

| Checkpoint | Goal | Learn |
|---|---|---|
| 1.1 Functions, modules, packages | Split code into modules; `if __name__ == "__main__":`; relative vs absolute imports. | Import system, module paths |
| 1.2 Types & dataclasses | Write a Pydantic `BaseModel` for a stats object; understand validation errors. | Pydantic v2 `BaseModel`, `ValidationError`, `Field` |
| 1.3 HTTP basics | Explain GET vs POST, status codes (200, 404, 422, 500, 502), query params vs path params, JSON bodies. | HTTP request/response cycle |
| 1.4 `httpx` | Call `https://httpbin.org/get` with `httpx.get`, `httpx.AsyncClient`, timeouts; inspect `response.status_code`, `response.json()`. | Sync vs async clients, timeouts, exceptions |

## Phase 2 — The LeetCode client

| Checkpoint | Goal | Learn |
|---|---|---|
| 2.1 GraphQL request | POST the `userPublicProfile` query to `https://leetcode.com/graphql`; get a JSON response with `matchedUser`. | Why GraphQL is one POST; `json={"query": ..., "variables": {...}}` |
| 2.2 Parse the response | Turn `acSubmissionNum` into a clean dict: `{"total": n, "easy": n, "medium": n, "hard": n}`. Handle `matchedUser: null`. | Indexing, list comprehensions, defensive parsing |
| 2.3 `fetch_stats(handle)` | Write `async def fetch_stats(handle) -> Stats`; handle timeout, non-200, unknown user with custom exceptions. | Custom exceptions, `raise ... from`, error boundaries |
| 2.4 Mocked tests | Test `fetch_stats` with `respx` or `httpx.MockTransport`: known user, unknown user, timeout, 500. | Why we don't hit the real API in tests; fixtures |

## Phase 3 — Storage (SQLite)

| Checkpoint | Goal | Learn |
|---|---|---|
| 3.1 Schema | Design a `snapshots` table: `id`, `username`, `total`, `easy`, `medium`, `hard`, `fetched_at`; create it with `sqlite3` (`CREATE TABLE IF NOT EXISTS`). | SQL DDL, primary key, timestamps, `row_factory = sqlite3.Row` |
| 3.2 Insert | `insert_snapshot(username, stats)` with parameterized queries (`?` placeholders). | SQL injection, why never f-strings in SQL |
| 3.3 Read | Fetch the latest snapshot and the one before it for a user (`ORDER BY fetched_at DESC LIMIT 2`). | `ORDER BY`, `LIMIT`, tuple vs dict rows |
| 3.4 Tests | In-memory DB (`sqlite3.connect(":memory:")`) for tests; test insert, latest, empty history. | Fixtures, isolation between tests |
| 3.5 (Optional stretch) SQLAlchemy | Rebuild the same layer on SQLAlchemy 2.0 sessions + models. | ORM vs raw SQL trade-offs |

## Phase 4 — `/stats` endpoint (the core)

| Checkpoint | Goal | Learn |
|---|---|---|
| 4.1 Wire it up | `GET /stats?user=` calls `fetch_stats` → `insert_snapshot` → returns current stats, previous snapshot, delta. | Dependency injection via `Depends`, orchestrating layers |
| 4.2 Error mapping | Unknown user → 404. Upstream down → 502. Missing param → 422 (FastAPI default). | `HTTPException`, try/except in routes |
| 4.3 Tests | Test `/stats` with a mocked client and a temp DB: first call (no delta), second call (delta present), unknown user 404, upstream 502. | `TestClient` / `httpx.ASGITransport`, dependency overrides |

## Phase 5 — Dashboard

| Checkpoint | Goal | Learn |
|---|---|---|
| 5.1 HTML page | `GET /dashboard?user=` returns HTML via Jinja2 template. | Jinja2 syntax, `TemplateResponse`, context dict |
| 5.2 Chart | Show a simple chart of history (Chart.js or a plain `<svg>`/CSS bars). | Render data into JS safely (`tojson`), escaping |
| 5.3 Link from API | `/` page links to `/dashboard` and `/docs`. | Routing, HTML basics |

## Phase 6 — Quality gates & deploy

| Checkpoint | Goal | Learn |
|---|---|---|
| 6.1 CI | `.github/workflows/ci.yml` runs `pytest` on push/PR; fix until green. | GitHub Actions syntax, matrix/setup-python, caching |
| 6.2 Full test run | All tests pass locally and in CI. | Test organization |
| 6.3 Deploy | Render/Railway: build + start commands, env vars; SQLite persistence caveat on ephemeral disks (be honest in README). | PaaS deploy, ephemeral vs persistent storage |
| 6.4 README | What, screenshot, architecture diagram, run instructions, "what I would improve". | Writing for a reader |
| 6.5 Pitch | A 90-second spoken pitch: problem, your contribution, tech choice, one hard bug, measured result. | Interview communication |

## How each session goes

1. You say which checkpoint you're on and what you tried.
2. You ask a specific question (concept, review, hint).
3. You do the work; mentor reviews the diff.
4. You "Prove" the checkpoint out loud in your own words.
5. Update `PROGRESS.md` (re-solve list + ticked checkpoints).

## Suggested order vs the roadmap

- Phase 0–1: Week 1–2 alongside NeetCode Arrays & Hashing.
- Phase 2–3: Week 2–5 alongside Two Pointers/Sliding Window/Stack.
- Phase 4: Week 5–7; `/stats` working by Week 4–5 checkpoint and tested by Week 8.
- Phase 5: Week 8–10 (dashboard) — roadmap says Project 1 with tests + deployed dashboard by Week 8; adjust if coursework bites (roadmap says: extend, don't skip patterns).
- Phase 6: Week 10–16; update README/resume bullet at Week 12.
