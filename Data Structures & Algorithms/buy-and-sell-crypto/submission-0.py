class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_p = prices[0]
        res = 0
        for p in prices:
            min_p = min(min_p, p)
            res = max(res, p - min_p)
        return res