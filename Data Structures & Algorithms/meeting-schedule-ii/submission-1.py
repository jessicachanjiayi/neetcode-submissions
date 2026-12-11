"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(i.start for i in intervals)
        ends = sorted(j.end for j in intervals)

        i,j = 0,0
        room = 0
        maxroom = 0

        while i < len(intervals):
            if starts[i] < ends[j]:
                room += 1
                i += 1
            else:
                room -= 1
                j += 1
            maxroom = max(room, maxroom)
        return maxroom 


        
            