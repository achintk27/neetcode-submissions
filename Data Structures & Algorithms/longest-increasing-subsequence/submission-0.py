class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        #maintain an array that contains the longest subsequence ending at that array 
        #initially all values are 1 
        longest_ending_at = [1] * len(nums)


        for current in range(len(nums)) :
            for earlier in range(current) :

                #for index 0 , there is no earlier so longest so far = 1 only 
                if nums[earlier] < nums[current] :

                    #when the prev number < current , we check if the length of the longest inc subarray is > what we had earlier. longest_ending_at[earlier] + 1 , here we take + 1 to add the length including current num
                    longest_ending_at[current] = max(longest_ending_at[current] , longest_ending_at[earlier] + 1)


        return max(longest_ending_at)