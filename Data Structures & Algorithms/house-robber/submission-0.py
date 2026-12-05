class Solution:
    def rob(self, nums: List[int]) -> int:
        
        #at each pos we need to decide weather we want to rob or skip the house 

        #initially no houses are robbed 
        one_house_back = 0 
        two_houses_back = 0

        #if we rob a house , we can rob the immediate next or previous house so the total money is the money in the two_houses_back + money in the house we are robbing 

        for money in nums:
            rob_this_house = two_houses_back + money

            #if we skip the house the money we have is equal to the money in previous house 
            skip_this_house = one_house_back 

            current_best = max(rob_this_house , skip_this_house)

            two_houses_back = one_house_back
            one_house_back = current_best
        
        return one_house_back
