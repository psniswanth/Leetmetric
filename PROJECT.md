# LeetMetric — project spec

## What it is

A small web service that tracks a LeetCode user's progress over time.

- **Problem it solves:** LeetCode shows your current stats, but not your history. LeetMetric snapshots a user's stats and shows the change over time ("+3 problems since yesterday").
- **Why this project:** uses Python (your strength), teaches API design, persistence, testing, deployment, and gives a live URL for your resume.
- **Timeline:** starts Day 1, live by ~11 Apr 2027 (Week 16 of the placement plan).

## Scope

### Must have

1. `GET /stats?user=<handle>` — fetches the user's LeetCode stats from LeetCode's public GraphQL endpoint (solved counts by difficulty, total), stores a snapshot in SQLite, and returns:
   - current stats
   - the previous snapshot (if any)
   - the delta since the previous snapshot
2. `GET /dashboard?user=<handle>` — a page showing the user's solved-today-vs-yesterday (or since-last-snapshot) with a simple chart.
3. Correct error handling: unknown LeetCode user → 404; LeetCode unreachable → 502/503 with a helpful message; bad input → 422.
4. Tests with pytest covering the API endpoints, the LeetCode client (mocked), and the storage layer.
5. GitHub Actions CI running the tests on every push.
6. README: what, screenshot, architecture diagram, how to run, what I would improve.
7. Deployed on Render (or Railway) with a live URL.

### Stretch (nice to have, not required)

- Compare two handles.
- Simple HTML page styling (no framework needed).
- A scheduled snapshot job.

### Out of scope

- Login/accounts.
- Any paid API or scraping that breaks LeetCode's terms. Use the public GraphQL endpoint only.
- A frontend framework (plain HTML + a chart library is enough; the point is the backend).

## Suggested tech stack

| Layer | Choice | Why |
|---|---|---|
| Web framework | FastAPI | Async, typed, auto docs at `/docs`, good for interviews |
| HTTP client | httpx (async) | Pairs with FastAPI; easy to mock in tests |
| Database | SQLite (`sqlite3` stdlib or SQLAlchemy 2.0) | Zero setup; SQL practice for interviews |
| Templates | Jinja2 (FastAPI `TemplateResponse`) | Plain HTML, no build step |
| Tests | pytest + pytest-asyncio + httpx `ASGITransport` | Fast, no running server needed |
| CI | GitHub Actions | `pytest` on push |
| Host | Render / Railway | Free tier |

## Suggested project layout

You are free to change this, but this is a reasonable shape:

```
app/
  __init__.py
  main.py          # FastAPI app, routes
  leetcode.py      # GraphQL client: fetch_stats(handle)
  db.py            # SQLite: init, insert_snapshot, latest_snapshots
  models.py        # Pydantic schemas for requests/responses
  templates/
    dashboard.html
tests/
  test_leetcode.py
  test_db.py
  test_stats_api.py
pyproject.toml or requirements.txt
.github/workflows/ci.yml
README.md
```

## LeetCode GraphQL endpoint (reference)

LeetCode has a public GraphQL API at `https://leetcode.com/graphql`. The query for a user's solved stats (as used by community projects):

```graphql
query userPublicProfile($username: String!) {
  matchedUser(username: $username) {
    username
    submitStats {
      acSubmissionNum {
        difficulty
        count
        submissions
      }
    }
  }
}
```

- `acSubmissionNum` contains entries for `All`, `Easy`, `Medium`, `Hard`.
- Unknown user → `matchedUser` is `null`.
- You may need a `User-Agent` / headers; check what the endpoint requires.

Note: this endpoint is undocumented and can change or rate-limit. Your client should handle timeouts and non-200 responses gracefully.

## Definition of done

- [ ] `uvicorn app.main:app --reload` runs locally and `/docs` shows the API.
- [ ] `/stats?user=<handle>` returns real data for a known handle and stores a snapshot.
- [ ] Calling it twice returns a delta.
- [ ] `/dashboard?user=<handle>` renders with a chart.
- [ ] `pytest` passes.
- [ ] CI is green on push.
- [ ] Live URL works.
- [ ] README has project overview, screenshot, architecture, run instructions, "what I'd improve".
