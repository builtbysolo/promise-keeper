# The Promise Keeper

Built during **Fly.io Hack-mas 2026** (Dec 26, 2026 - Jan 1, 2027), starting on Dec 26, 2026.

Most agents grade their own homework. The Promise Keeper records a promise with a deadline, then checks real evidence through a Sprites connector, GitHub in this build, and grades it **kept**, **late**, **broken**, or still **pending** from the evidence timestamp, not from self-report.

## Live demo

- Demo: https://promise-keeper-cal4f.sprites.app/demo
- Health and endpoint list: https://promise-keeper-cal4f.sprites.app/
- Grade one promise: `GET /grade?deadline=<ISO-8601>&evidence_at=<ISO-8601>` or `POST /grade` with JSON `{"deadline": "...", "evidence_at": "..."}`

The demo page grades two real promises from this build: shipping the first commit during Hack-mas (evidence: GitHub commit `1f369a5` on Dec 26, 2026, graded kept) and submitting the Hack-mas entry (graded pending until its deadline).

## How verification works

1. A promise is recorded with a deadline and the evidence that would prove it, for example a commit, issue, or pull request in a GitHub repository.
2. Evidence is fetched through the Sprites connector gateway from inside the Sprite. The Sprite sends no Authorization header and holds no GitHub token; the gateway attaches the credential, so the key never enters the Sprite or this repo.
3. The grading rule in `app.py` compares the evidence timestamp with the deadline: evidence at or before the deadline is **kept**, evidence after it is **late**, no evidence after the deadline is **broken**, and no evidence before the deadline is **pending**. Deterministic code decides the verdict.

Verified live on Dec 26, 2026: from inside the Sprite, `GET /user` and `GET /user/repos` through the GitHub connector gateway both returned HTTP 200 with no Authorization header sent by the Sprite.

## Run locally

```bash
python3 app.py
# then open http://localhost:8080/demo
```

No dependencies beyond the Python standard library.
