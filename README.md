# Placement Project — LeetMetric

Your Project 1 from the VIT CSE placement roadmap (`C:\Users\Phoenix\research\2026-12-21-personal-vit-cse-placement-roadmap.md`).

**You write every line of code. Your mentor (this assistant) explains, reviews, questions, and unblocks — never writes implementation for you.**

## The product

A small web service that tracks LeetCode progress:

- `GET /stats?user=<handle>` — pulls a user's solved counts (easy/medium/hard, total) from LeetCode's public GraphQL endpoint, stores a snapshot in SQLite, returns current stats + change since the previous snapshot.
- `GET /dashboard` — a page showing "solved today vs yesterday" with a simple chart.
- Tests with pytest, GitHub Actions CI, a short README with screenshots, deployed on Render/Railway.

Full spec: `PROJECT.md` · Learning path: `CURRICULUM.md` · Your tracker: `PROGRESS.md`

## How we work together (mentor rules)

1. **You code.** The mentor never writes implementation files, no code dumps to "just copy".
2. **You ask, mentor explains.** Ask about a concept, a bug, a review — you get explanations, questions, and worked examples on *toy* problems, not your solution.
3. **Checkpoints are yours to pass.** Before moving on, you explain the concept in your own words and it works in your repo.
4. **TDD as a habit.** Write the failing test first, then the code that makes it pass. The mentor reviews tests, not implementation.
5. **Debugging:** the mentor points at the symptom and asks questions — you find the fix.
6. **Stuck > 45 min?** Say where you got to; the mentor gives the next hint, not the answer.

## Roadmap context

- Week 1 (21–27 Dec 2026): start NeetCode 150 (Arrays & Hashing ×9), create the repo, get FastAPI hello-world deployed.
- Week 4 checkpoint: `/stats` returns LeetCode data; resume draft started.
- Week 8: tests + deployed dashboard; resume v1.
- Week 16 (11 Apr 2027): Project 1 live + repo + resume v1 + mock interview #1.

## Status

Nothing built yet. Next step: read `PROJECT.md`, then `CURRICULUM.md`, and start Checkpoint 0.1.
