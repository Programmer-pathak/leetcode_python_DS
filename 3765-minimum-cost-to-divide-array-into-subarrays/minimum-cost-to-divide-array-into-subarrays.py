from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        for l in range(n - 1, -1, -1):
            suffix_cost = total_cost - pref_cost[l]
            k_penalty = k * suffix_cost
            best = float('inf')
            
            for r in range(l, n):
                subarray_cost = pref_nums[r + 1] * (pref_cost[r + 1] - pref_cost[l])
                cand = subarray_cost + k_penalty + dp[r + 1]
                if cand < best:
                    best = cand
                    
            dp[l] = best
            
        return dp[0]