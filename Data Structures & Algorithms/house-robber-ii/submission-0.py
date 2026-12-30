class Solution:
    def rob(self, nums: List[int]) -> int:
        # Handle single house (since nums.length >= 1) and run linear DP on both slices
        return max(
            nums[0],
            self.helper(nums[1:]),
            self.helper(nums[:-1]),
        )

    def helper(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for n in nums:
            newRob = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = newRob

        return rob2