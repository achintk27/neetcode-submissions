"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        #we can sort the intervals , if any of the end time > start time of next just return false 
        #sort based on the starting value
        intervals.sort(key = lambda x : x.start)

        for i in range(1, len(intervals)) :
            
            #compare the start time of a meeting with end time of previous meeting 
            if intervals[i].start < intervals[i - 1].end :
                return False 
        
        return True 

