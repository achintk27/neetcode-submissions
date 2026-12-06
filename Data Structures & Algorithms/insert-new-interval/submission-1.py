class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        #we will look into this in 3 parts 

        #part 1 : the end of the interval in the intervals array < start of new interval , in this case the original interval is simply added into results 

        #part 2 : the start of original interval < end of new interval , we need to merge. the smaller start will be the new start and larger end will be new end. 

        #part 3 : when the new interval is supposed to come last 

        result = []
        index = 0

        new_start , new_end = newInterval

        #part 1 
        while index < len(intervals) and intervals[index][1] < new_start : 
            result.append(intervals[index])
            index += 1
        

        #part 2 
        while index < len(intervals) and intervals[index][0] <= new_end : 
            new_start = min(new_start , intervals[index][0])
            new_end = max(new_end , intervals[index][1]) 
            index += 1 
        
        result.append([new_start , new_end])

        #part 3 
        while index < len(intervals) :
            result.append(intervals[index])
            index += 1
        
        return result
    
        
