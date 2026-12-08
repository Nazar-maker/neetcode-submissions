"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda time:time.start)
        rooms = []

        for i in range(len(intervals)):
            if rooms and rooms[0] <= intervals[i].start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, intervals[i].end)

        return len(rooms)