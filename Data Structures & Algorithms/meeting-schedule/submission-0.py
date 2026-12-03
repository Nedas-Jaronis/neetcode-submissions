"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        stk = []
        for iv in intervals:
            start, end = iv.start, iv.end
            if stk:
                if stk[-1][1] > start:
                    return False
            stk.append((start, end))

        return True