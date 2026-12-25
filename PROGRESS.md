# Progress

Update this file yourself after each session. Tick a checkpoint only after the "Prove" step.

## Checkpoints

- [x] 0.1 Repo & venv
- [x] 0.2 Install & run Python
- [x] 0.3 First route
- [x] 0.4 Deploy hello
- [x] 1.1 Functions, modules, packages
- [ ] 1.2 Types & dataclasses
- [ ] 1.3 HTTP basics
- [ ] 1.4 httpx
- [ ] 2.1 GraphQL request
- [ ] 2.2 Parse the response
- [ ] 2.3 fetch_stats(handle)
- [ ] 2.4 Mocked tests
- [ ] 3.1 Schema
- [ ] 3.2 Insert
- [ ] 3.3 Read
- [ ] 3.4 Tests
- [ ] 3.5 SQLAlchemy (stretch)
- [ ] 4.1 Wire up /stats
- [ ] 4.2 Error mapping
- [ ] 4.3 Tests
- [ ] 5.1 HTML page
- [ ] 5.2 Chart
- [ ] 5.3 Link from API
- [ ] 6.1 CI
- [ ] 6.2 Full test run
- [ ] 6.3 Deploy
- [ ] 6.4 README
- [ ] 6.5 Pitch

## Re-solve (redo) list

Problems/concepts you had to look up — revisit from memory in 1 week:

- `if __name__ == "__main__"` (quotes!) and relative vs absolute imports / `sys.path` (revisit 1 Jan 2027)

## Session log

- 2026-12-21 — project scaffolded; mentor rules set; awaiting Checkpoint 0.1.
- 2026-12-22 — 0.1 done (3 commits: gitignore, requirements, init). 0.2 in progress: 7 packages installed into `.venv` (fastapi 0.168.3, httpx 0.29.0, Jinja2 3.1.6, pytest 9.2.0, pytest-asyncio 1.5.0, respx 0.23.1, uvicorn 0.58.0). Resume work: 7 skills installed globally; resume v3 compiled (1 page) — left here.
- 2026-12-22 — resume edits done (CGPA 9.53, B.Tech name, IITM present, certs removed, hyperlink, internship bullets quantified).
- 2026-12-25 — 0.1–0.3 ticked. `.venv` has fastapi 0.168.4, httpx 0.29.0, uvicorn 0.58.0, pytest 9.2.0 etc.; venv rebuilt. app/main.py with GET / (currently `{"message":"Hello world!"}`), requirements.txt pinned (65 lines, but UTF-16 — fix to ASCII), app/__init__.py missing. Next: 0.4 deploy hello on Render.
- 2026-12-25 — 0.4 DONE: live at https://leetmetric-1y5x.onrender.com/ (`{"message":"hello"}`), `/docs` OK. Fixed UTF-16 requirements, ASCII response, app/__init__.py. Render build failed once because Root Directory was wrong; set PYTHON_VERSION=3.13.7.
- 2026-12-25 — 1.1 DONE: `app/greeting.py` (`greet`, `__main__` guard), `app/main.py` uses greet on `/` and `/greeting/{name}`. Fixed `__main__` quotes, dict-vs-str return. Re-solve: imports/sys.path.
