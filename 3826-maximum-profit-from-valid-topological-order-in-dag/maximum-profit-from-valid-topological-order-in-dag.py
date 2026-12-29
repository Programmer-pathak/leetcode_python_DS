from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum((i + 1) * s for i, s in enumerate(sorted(score)))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        nodes = [(1 << i, prereq[i], score[i]) for i in range(n)]

        full_mask = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = mask.bit_count() + 1
            for bit, pre, s in nodes:
                if not (mask & bit) and (mask & pre) == pre:
                    nmask = mask | bit
                    val = cur + s * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[full_mask]