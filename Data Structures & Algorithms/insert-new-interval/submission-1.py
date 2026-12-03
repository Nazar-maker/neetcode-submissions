class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start = newInterval[0]
        end = newInterval[1]
        res = []
        for i in range(len(intervals)):
            if start > intervals[i][1]:
                res.append(intervals[i])
            elif end < intervals[i][0]:
                res.append([start, end])
                res += intervals[i:]
                return res
            elif end < intervals[i][1]:
                temp = [min(start, intervals[i][0]), intervals[i][1]]
                res.append(temp)
                res += intervals[i+1:]
                return res
            else:
                temp = [min(start, intervals[i][0]), max(end, intervals[i][1])]
                start = temp[0]
                end = temp[1]
        
        res.append([start, end])
        return res

