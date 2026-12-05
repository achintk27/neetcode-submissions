class Solution:
    def rob(self, nums: List[int]) -> int:

        #similar to house robber 1 , only difference is we need to skip either 1st or last house

        #if theres only one house return money there
        if len(nums) == 1 :
            return nums[0]

        
        #we just use helper function to leave out 1st or last 
        def rob(houses) :
            two_houses_back = 0 
            one_house_back = 0 

            for money in houses :
                rob_this_house = money + two_houses_back
                skip_this_house =  one_house_back

                curr_best = max(rob_this_house , skip_this_house)

                two_houses_back = one_house_back
                one_house_back = curr_best
            
            return one_house_back
        
        #call the helper function to skip last or 1st , we try both 
        skip_last = rob(nums[:-1])
        skip_first = rob(nums[1:])
    
        return max(skip_last , skip_first)


        



        