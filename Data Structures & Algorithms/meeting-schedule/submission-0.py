# Definition of Interval:
# class Interval(object):
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # 1. Sort intervals by start time
        intervals.sort(key=lambda i: i.start)

        # 2. Check adjacent intervals for overlap
        for i in range(1, len(intervals)):
            i1 = intervals[i - 1]
            i2 = intervals[i]

            # Back-to-back meetings like (0, 8) and (8, 10) are allowed
            if i1.end > i2.start:
                return False

        return True