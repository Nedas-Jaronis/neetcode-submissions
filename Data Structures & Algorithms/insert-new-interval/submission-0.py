class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        startNew, endNew = newInterval[0], newInterval[1]
        intervals.append([startNew, endNew])
        intervals = sorted(intervals, key=lambda x: x[0])
        stk = []
        for start, end in intervals:
            if stk and start <= stk[-1][1]:
                stk[-1][1] = max(stk[-1][1], end)
            else:
                stk.append([start, end])
        
        return stk