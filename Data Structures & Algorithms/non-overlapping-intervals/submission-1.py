class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda pair:pair[1])
        start = intervals[0][0]
        end = intervals[0][1]
        res = 0
        print(intervals)
        for i in range(1, len(intervals)):
            if end > intervals[i][0]:
                res += 1
                end = min(intervals[i][1], end)

                continue
            start = intervals[i][0]
            end = intervals[i][1]

        return res
        
