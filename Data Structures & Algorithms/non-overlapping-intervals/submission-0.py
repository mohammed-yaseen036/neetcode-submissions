class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # 1. Sort intervals by start time
        intervals.sort(key=lambda i: i[0])
        res = 0
        prevEnd = intervals[0][1]

        # 2. Iterate from the second interval
        for start, end in intervals[1:]:
            if start >= prevEnd:
                # Non-overlapping (touching endpoints like [1, 2] and [2, 3] are allowed)
                prevEnd = end
            else:
                # Overlapping: greedily remove the one that ends later
                res += 1
                prevEnd = min(prevEnd, end)

        return res