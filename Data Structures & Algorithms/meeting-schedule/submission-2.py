class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __lt__(self, other):
        return self.start < other.start

import heapq
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) <= 1:
            return True

        heapq.heapify(intervals)

        curr = heapq.heappop(intervals)
        while intervals:
            nxt = heapq.heappop(intervals)
            if curr.end > nxt.start:
                return False   
            curr = nxt
        return True
        

