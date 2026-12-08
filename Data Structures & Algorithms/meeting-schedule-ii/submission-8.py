"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # if len(intervals) == 0: return 0
        intervals.sort(key=lambda time:time.start)
        # prevEnd = intervals[0].end
        vacancy = []

        for i in range(len(intervals)):
            if vacancy and vacancy[0] <= intervals[i].start:
                heapq.heappop(vacancy)
            heapq.heappush(vacancy, intervals[i].end)

        return len(vacancy)