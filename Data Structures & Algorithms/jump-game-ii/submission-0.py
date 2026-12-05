class Solution:
    def jump(self, nums: List[int]) -> int:
        
        jumps = 0 
        current_end = 0
        farthest = 0 

        for index in range(len(nums)-1) :
            farthest = max(farthest , index + nums[index])

            #only increase the jumps count at an index if from that index we can reach the farthest point so far. eg : [2,4,1,1,1,1] from index 1 we can go to 2 or index 1 at from index 1 we could reach 5 , but from 2 we reach only 3 , so we go to index 1. Current end tells us the max length we could go from that index. we only add jumps when we check all indexes till current end
            if index == current_end :
                jumps += 1
                current_end = farthest 
        
        return jumps