# Definition of Interval:
# class Interval(object):
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # 1. Extract and sort start times and end times independently
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        res = count = 0
        s = e = 0

        # 2. Sweep through events with two pointers
        while s < len(intervals):
            if start[s] < end[e]:
                # A meeting starts before the earliest ongoing meeting ends
                s += 1
                count += 1
            else:
                # A meeting has ended (touching times like 8 == 8 free a room)
                e += 1
                count -= 1
            res = max(res, count)

        return res