class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        #create a new array to store the final merged outputs
        # just iterate through the intervals array and if the start of a new interval < the end of the last merged interval , merge it with that. Otherwise add to new merged interva;

        if not intervals :
            return []


        #sort the intervals based on start values 
        intervals.sort(key = lambda interval : interval[0]) 

        #create the array the with contain merged intervals to output , it contains the 1st interval as its going to be a new interval.  
        merged = [intervals[0]]

        for current in intervals[1:]  :

            #previous is the latest merged interval in the merged array 
            previous = merged[-1]

            if current[0] <= previous[1] :
                
                #when the intervals need to be merged , the end will be the max of the 2 ends 
                previous[1] = max(previous[1] , current[1])
            
            #if not , create a new value in the merged array 
            else :
                merged.append(current)
        
        return merged


        