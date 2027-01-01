from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # dp[i] represents the minimum cost to reach the top starting from index i.
        next1 = 0  # cost from i + 1 (base case: top is 0)
        next2 = 0  # cost from i + 2

        for i in range(len(cost) - 1, -1, -1):
            curr = cost[i] + min(next1, next2)
            next2 = next1
            next1 = curr

        # You may start at index 0 or index 1.
        return min(next1, next2)