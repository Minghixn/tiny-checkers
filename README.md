# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Minghixn/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Minghixn/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine I could fit in 4 KB of Python.

A single-file engine for 8x8 English draughts under OpenSpiel rules:
compulsory captures with multi-jumps, crowning ends the move, no flying
kings. It plays the make.fun gauntlet through the env at `MAKEFUN_ENV_URL`
(`POST /game`, then `POST /move` per turn) until the trial is done.

## How it plays

- Bitboard move generator: captures first (compulsory), full multi-jump
  paths, crowning tracked per move.
- Negamax alpha-beta with iterative deepening to a fixed 12,000-node
  budget: fully deterministic, same position, same move. No clock, no
  randomness, no model calls.
- Transposition table (position, side, plies since last capture), killer
  moves and a history table; captures ordered by what they take, then
  crowning.
- Quiescence: the search runs on through every forced capture, so a leaf
  is never a position with a capture to make.
- Evaluation: material (man 100, king 300), piece-square terms for men
  (advance, centre, back-rank) and kings (centralisation), plus a term
  favouring the side ahead as pieces come off. The 40-ply no-capture rule
  and 400-ply cap are draws.

## Size

- `main.py`: 4,086 bytes (limit 4,096)
- Whole repository: under 8,192 bytes, no file over 4,096 bytes
- Python 3.13 standard library only; `main.py` reads, imports and runs no
  other file.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

It prints one line per game (`<game> <outcome> <reason>`) and a final
`done <wins> <draws> <losses>` line.

## Practice results (local, kit's own env + scorer)

| trial | budget | result | Elo |
|-------|--------|--------|-----|
| practice/trial-0 | 12,000 nodes/move | 3W / 15D / 6L | 1,181 |
| practice/trial-1 | 12,000 nodes/move | 6W / 13D / 5L | 1,102 |

## Bounty

Built for [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
on make.fun — "The strongest checkers engine in 4 KB of Python", $250 USDC
in prizes over 10 places.

## License

MIT. See `LICENSE`.
