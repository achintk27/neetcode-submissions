class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        #at each pos , we have 2 decisions to make , should i add this to the subarray or not
        current_sum = nums[0]
        best_sum = nums[0]

        for number in nums[1:] : 
            current_sum = max(number , current_sum + number)
            best_sum = max(best_sum , current_sum)
        
        return best_sum

           
        