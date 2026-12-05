class Solution:
    def canJump(self, nums: List[int]) -> bool:

        #greedy approch : dont try all possibel variations , choose from what is best so far

        #we keep track of furthest at all times
        farthest = 0
        last_index = len(nums) - 1

        #we will have index and max_jump for all values 
        for index , max_jump in enumerate(nums) :

            #if we have gotten a jump further ahead of the current index , dont waste time on this index. eg : [1,2,0,1,0] from index 1 we can go to index 3 , so dont check index 2 
            if index > farthest :
                return False 
            
            #compare furthest so far with furthest after this jump
            farthest = max(farthest , index + max_jump)

            if farthest >= last_index :
                return True 
        
        return True 




        