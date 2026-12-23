from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur_sum = nums[0]
        max_sum = nums[0]

        for n in nums[1:]:
            cur_sum = max(n, cur_sum + n)
            if cur_sum > max_sum:
                max_sum = cur_sum

        return max_sum
        