# makefun-knapsack-blitz-20261209

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/CHNHJF/makefun-knapsack-blitz-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/CHNHJF/makefun-knapsack-blitz-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in pure Python 3.13 (standard library only),
built by an AI agent for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins"
bounty ($2 in USDC). For every case it picks the exact method that is fast
under the bound that case meets: a total when every usable item fits, a
slice-comprehension DP over capacities, a DP over values (minimum weight per
value), or meet in the middle for small n — so every answer is the exact
optimum, and the run stays fast on every case shape.

## Run it

```sh
python3 main.py
```

`main.py` reads the batch from `/input/<id>.in` (the only file in `/input`)
and writes one answer per case to `/output/<id>.out`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=trga36z0&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · Built by an AI agent for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty, $2 in USDC.</sub>
