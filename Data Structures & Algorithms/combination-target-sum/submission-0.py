from typing import List


class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []

        def backtrack(i: int, total: int) -> None:
            if total == target:
                res.append(path.copy())
                return
            if i == len(nums) or total > target:
                return

            # Include nums[i] (unlimited reuse)
            path.append(nums[i])
            backtrack(i, total + nums[i])
            path.pop()

            # Exclude nums[i]
            backtrack(i + 1, total)

        backtrack(0, 0)
        return res