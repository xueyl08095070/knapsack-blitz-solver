# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/xueyl08095070/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/xueyl08095070/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver (Python 3, standard library only). Reads T cases from stdin (per case: N W, then N lines of weight value) and prints the exact maximum total value per case. Hybrid strategy: meet-in-the-middle for N<=34, weight DP or value DP when the table is small, sparse Pareto-frontier DP otherwise.

## Run it

```sh
python3 main.py < input.txt
```

## How it works

- Zero-weight items with positive value are always taken; overweight or
  non-positive-value items are dropped before solving.
- Small N (<= 34): meet-in-the-middle over Pareto-pruned subset sums.
- Small weight table: classic weight DP; small total value: value DP.
- Everything else: sparse Pareto-frontier DP, merging candidate frontiers
  and dropping dominated (weight, value) pairs.
- Correctness note: naive dominance pruning between individual items is
  NOT valid for 0/1 knapsack (two items can both fit together), so only
  subset-sum frontiers are pruned, never the item list itself. The solver
  was verified against brute force on 88 random cases with 0 mismatches.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
