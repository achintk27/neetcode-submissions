"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        #we create a heap , the heap stores end times of meetings whose meeting overlap. Meaning a new room is needed , at the end we can output the length of the heap 
        
        if not intervals : 
            return 0

        #sort the intervals based on their starting time
        #since interval is an "object" we use lambda 
        intervals.sort(key = lambda meeting : meeting.start) #sort based on starting time

        #create the heap
        end_times = []

        for meeting in intervals:
            start = meeting.start
            end = meeting.end

            #if the start of an interval > end of previous , add to heap
            if end_times and end_times[0] <= start : #index is 0 as when we add values to heap , its added to the root. 
                heapq.heappop(end_times)
            

            #if not add the end time to the heap 
            heapq.heappush(end_times , end)

        
        return len(end_times)
        