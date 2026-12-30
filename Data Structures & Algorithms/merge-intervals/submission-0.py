class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # 1. Sort intervals by their start value
        intervals.sort(key=lambda i: i[0])
        output = [intervals[0]]

        # 2. Iterate through the rest and merge overlapping ones
        for start, end in intervals[1:]:
            lastEnd = output[-1][1]

            if start <= lastEnd:
                # Overlapping: extend the end of the last interval
                output[-1][1] = max(lastEnd, end)
            else:
                # Non-overlapping: add as a new interval
                output.append([start, end])

        return output