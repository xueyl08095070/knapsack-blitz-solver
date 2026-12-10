"""0/1 Knapsack Blitz: Fastest Solver Wins
make.fun bounty: https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313

Python 3.13, standard library only, no network.
Input:  T, then per case: N W, then N lines of weight value.
Output: one line per case, the exact maximum achievable total value.

Strategy (exact optimal, hybrid for speed):
  * zero-weight positive-value items are always taken; overweight / zero-value items dropped
  * N <= 34: meet-in-the-middle
  * otherwise weight DP (slice list-comprehension) when N*W is small,
    value DP when total value is small, else sparse Pareto-frontier DP
"""

import sys
from bisect import bisect_right


def _subsets(items, W):
    """All (weight, value) subset sums within W, Pareto-pruned.

    Returned sorted by weight with strictly increasing values, so the
    value at index i is the best value achievable with weight <= w[i].
    """
    sums = [(0, 0)]
    for w, v in items:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    sums.sort()
    out = []
    best_v = -1
    for w, v in sums:
        if v > best_v:
            out.append((w, v))
            best_v = v
    return out


def _mitm(items, W):
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    rw = [w for w, _ in right]
    rv = [v for _, v in right]
    best = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > best:
                best = tot
    return best


def _weight_dp(items, W):
    dp = [0] * (W + 1)
    for wt, val in items:
        dp[wt:] = [a if a >= b + val else b + val
                   for a, b in zip(dp[wt:], dp)]
    return dp[W]


def _value_dp(items, W, sum_v):
    INF = 10 ** 18
    dp = [INF] * (sum_v + 1)
    dp[0] = 0
    for wt, val in items:
        dp[val:] = [a if a <= b + wt else b + wt
                    for a, b in zip(dp[val:], dp)]
    best = 0
    for v in range(sum_v, -1, -1):
        if dp[v] <= W:
            best = v
            break
    return best


def _sparse_dp(items, W):
    frontier = [(0, 0)]  # sorted by weight, values strictly increasing
    for wt, val in items:
        cand = [(fw + wt, fv + val) for fw, fv in frontier if fw + wt <= W]
        merged = []
        i = j = 0
        n, m = len(frontier), len(cand)
        while i < n and j < m:
            if frontier[i][0] < cand[j][0]:
                merged.append(frontier[i])
                i += 1
            elif frontier[i][0] > cand[j][0]:
                merged.append(cand[j])
                j += 1
            else:  # same weight: keep only the larger value
                merged.append(frontier[i] if frontier[i][1] >= cand[j][1]
                              else cand[j])
                i += 1
                j += 1
        merged.extend(frontier[i:])
        merged.extend(cand[j:])
        frontier = []
        best_v = -1
        for w, v in merged:
            if v > best_v:
                frontier.append((w, v))
                best_v = v
    return frontier[-1][1] if frontier else 0


def knapsack(items, W):
    if not items or W <= 0:
        return 0
    # NOTE: no dominance pruning. The naive rule "drop j if some i has
    # w_i <= w_j and v_i >= v_j" is WRONG for 0/1 knapsack: e.g. items
    # (8,25) and (22,20) with W=32 -- the optimum takes both (45), but
    # the rule would drop (22,20) and return 25. (It only holds when the
    # two items can never be taken together, i.e. w_i + w_j > W.)
    total_w = sum(w for w, _ in items)
    if total_w <= W:
        return sum(v for _, v in items)
    n = len(items)
    if n <= 34:
        return _mitm(items, W)
    total_v = sum(v for _, v in items)
    if n * W <= 20_000_000:
        return _weight_dp(items, W)
    if total_v <= 300_000 and n * total_v <= 20_000_000:
        return _value_dp(items, W, total_v)
    return _sparse_dp(items, W)


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    pos = 1
    out = []
    for _ in range(t):
        n = data[pos]
        W = data[pos + 1]
        pos += 2
        base = 0
        items = []
        for _ in range(n):
            w = data[pos]
            v = data[pos + 1]
            pos += 2
            if v <= 0:
                continue
            if w <= 0:
                base += v
            elif w <= W:
                items.append((w, v))
        out.append(str(base + knapsack(items, W)))
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    solve()
