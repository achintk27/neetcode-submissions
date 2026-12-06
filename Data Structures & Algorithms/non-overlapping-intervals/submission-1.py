class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        #sort based on end , this means we will have to remove fewer
        intervals.sort(key = lambda interval : interval[1])

        removed = 0 
        
        #remeber the last_removed_end
        last_kept_end = float("-inf")

        for start , end in intervals : 

            if start < last_kept_end : 
                removed += 1 
            
            #else update the last kept end to the end of the current interval end
            else:
                last_kept_end = end
        
        return removed