# The Promise Keeper

Built during **Fly.io Hack-mas 2026** (Dec 26, 2026 - Jan 1, 2027), starting on Dec 26, 2026.

The Promise Keeper records promises with deadlines, wakes on a Fly.io Sprite, and verifies whether each promise was actually kept using real evidence from a Sprites connector instead of self-report. It grades every promise as **kept**, **late**, or **broken**.

## Day 1 status

- Sprite: `promise-keeper` (org `lantern-ledger`)
- Connector: GitHub, via the Sprites gateway from inside the Sprite, with no Authorization header sent by the Sprite and no token stored on the Sprite.
- Verified on Day 1: `GET /user` and `GET /user/repos` through the gateway both returned HTTP 200.
- `app.py` is a minimal health-endpoint scaffold for the service.

## How verification will work

1. A promise is recorded with a deadline and the evidence that would prove it (for example, a commit, issue, or pull request in a GitHub repository).
2. The Sprite wakes up and checks the connector for that evidence.
3. The promise is graded kept, late, or broken based on the evidence timestamp versus the deadline.
