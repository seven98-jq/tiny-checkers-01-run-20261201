# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/seven98-jq/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/seven98-jq/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one Python file under 4,096 bytes: alpha-beta search with iterative deepening to depth 8, a fixed 30,000-node budget per move (never a clock, so replays play the same moves), quiescence over captures, a transposition table, and a piece-square evaluation (man 100, king 130). It plays 8x8 English draughts through the make.fun env.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

It plays every game of the trial through the env (`POST /game`, `POST /move`) and exits when the trial is done.

## Files

- `main.py` — the whole engine (3,785 bytes)
- `README.md` — this file
- `LICENSE` — MIT

---

Entered on [make.fun](https://make.fun/?ref=mv03h3xa&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
