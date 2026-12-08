class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda pair: pair[0])
        print(intervals)
        start = intervals[0][0]
        end = intervals[0][1]
        res = []
        for i in range(1, len(intervals)):
            if end < intervals[i][0]:
                res.append([start, end])
                start = intervals[i][0]
                end = intervals[i][1]
                continue

            # start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])

        res.append([start, end])
        return res