#!/usr/bin/env python3
"""Exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz" bounty.

Reads one batch file from /input/<id>.in and writes one answer per case to
/output/<id>.out. Standard library only, Python 3.13.

Input format: first line T; per case a line "N W" then N lines "weight value".
Answer per case: the maximum total value of a subset whose total weight is
at most W, each item taken at most once.

Every case is guaranteed to meet at least one of four bounds, and this solver
picks, per case, the exact method that is fast under the cheapest bound:

  1. all usable items fit (total weight <= W)  -> answer is the total value;
  2. n * min(W, total weight) small            -> DP over capacities;
  3. n * total value small                     -> DP over values
                                                  (min weight per value);
  4. n <= 30                                   -> meet in the middle.

Items heavier than W and items of value 0 never change the optimum and are
dropped up front (a value-0 item adds nothing to any total).
"""

import os
import sys
from bisect import bisect_right

DP_LIMIT = 4_000_000  # cell-update budget for picking a DP over MITM


def dp_capacity(items, cap):
    """Max value with total weight <= cap. items: [(w, v)], v > 0, w <= cap.

    dp[c] = best value of a subset weighing exactly c (0 also stands for
    "no subset", which is safe because all values are >= 0); the answer is
    max(dp). The inner update is a slice comprehension, which runs the
    per-cell work in one tight loop.
    """
    dp = [0] * (cap + 1)
    hi = 0  # largest weight reachable with the items seen so far
    for w, v in items:
        nhi = hi + w
        if nhi > cap:
            nhi = cap
        src = dp[: nhi + 1 - w]
        dst = dp[w : nhi + 1]
        dp[w : nhi + 1] = [a if a >= b + v else b + v for a, b in zip(dst, src)]
        hi = nhi
    return max(dp)


def dp_value(items, cap, total_value):
    """Max total value whose min total weight is <= cap.

    dp[x] = minimum total weight of a subset with total value exactly x
    (INF when unreachable). Same slice-comprehension update as dp_capacity.
    """
    INF = 1 << 62
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    hi = 0  # largest value reachable so far
    for w, v in items:
        nhi = hi + v
        if nhi > total_value:
            nhi = total_value
        src = dp[: nhi + 1 - v]
        dst = dp[v : nhi + 1]
        dp[v : nhi + 1] = [a if a <= b + w else b + w for a, b in zip(dst, src)]
        hi = nhi
    for x in range(total_value, 0, -1):
        if dp[x] <= cap:
            return x
    return 0


def _subsets(items):
    """All (weight, value) subset sums of items, built by doubling."""
    ws = [0]
    vs = [0]
    for w, v in items:
        ws += [x + w for x in ws]
        vs += [x + v for x in vs]
    return ws, vs


def meet_middle(items, cap):
    """Exact answer by meet in the middle; used when n <= 30."""
    half = len(items) // 2
    aws, avs = _subsets(items[:half])
    bws, bvs = _subsets(items[half:])
    # Pareto frontier of the second half: sorted by weight, values strictly
    # increasing (prefix maxima), so a binary search gives the best partner.
    pairs = sorted(zip(bws, bvs))
    fw = []
    fv = []
    best = -1
    for w, v in pairs:
        if v > best:
            best = v
            fw.append(w)
            fv.append(v)
    ans = 0
    for w, v in zip(aws, avs):
        room = cap - w
        if room < 0:
            continue
        i = bisect_right(fw, room) - 1
        if i >= 0:
            cand = v + fv[i]
            if cand > ans:
                ans = cand
    return ans


def solve_case(weights, values, cap):
    items = []
    total_w = 0
    total_v = 0
    for w, v in zip(weights, values):
        if w <= cap and v > 0:
            items.append((w, v))
            total_w += w
            total_v += v
    if not items:
        return 0
    if total_w <= cap:
        return total_v
    n = len(items)
    eff_cap = cap if cap < total_w else total_w
    cost_cap = n * eff_cap
    cost_val = n * total_v
    # Cheapest DP first; meet in the middle when both DPs are dear and n is
    # small; the other DP next. The guarantee means one of these is always
    # cheap; the last two lines only keep an out-of-brief case from asking
    # for a gigantic array, by taking the smaller of the two DP widths.
    if cost_cap <= cost_val and cost_cap <= DP_LIMIT:
        items.sort()  # ascending weight: reachable width grows slowly
        return dp_capacity(items, eff_cap)
    if cost_val <= cost_cap and cost_val <= DP_LIMIT:
        return dp_value(items, cap, total_v)
    if n <= 34:
        return meet_middle(items, cap)
    if cost_val <= DP_LIMIT:
        return dp_value(items, cap, total_v)
    if cost_cap <= DP_LIMIT:
        items.sort()
        return dp_capacity(items, eff_cap)
    if total_v <= eff_cap:
        return dp_value(items, cap, total_v)
    items.sort()
    return dp_capacity(items, eff_cap)


def main():
    in_dir = "/input" if os.path.isdir("/input") else "input"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        cap = nums[pos + 1]
        pos += 2
        end = pos + 2 * n
        case = nums[pos:end]
        pos = end
        out.append(str(solve_case(case[0::2], case[1::2], cap)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
