import heapq
from typing import List


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # Sort intervals by their start value
        intervals.sort()

        min_heap = []
        res = {}
        i = 0

        # Process unique queries in ascending order
        for q in sorted(queries):
            # Add all intervals that start at or before q
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(min_heap, (r - l + 1, r))
                i += 1

            # Remove intervals that end before q
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)

            # Top of heap is the smallest valid interval
            res[q] = min_heap[0][0] if min_heap else -1

        return [res[q] for q in queries]