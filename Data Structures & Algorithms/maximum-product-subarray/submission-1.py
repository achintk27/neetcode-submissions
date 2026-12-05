class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        # we maintain 3 answers 
        # smallest ending , largest ending , best ending 
        # we need smallest ending as well because if we have 3 nums [ 2 , -3 , -3] , after multiplying frist 2 values -6 is smallest product and 2 is largest ending. Now when we multiply with the 3rd value , the smallest product when multiplied by another negative value gives us a value > the largest so far

        #for the first value , largest , smallest and best is the same value
        smallest_ending_here = nums[0]
        largest_ending_here = nums[0]
        best_here = nums[0]

        #check prod from 2nd number onwards
        for number in nums[1:] :
            
            use_number_alone = number
            extend_largest = largest_ending_here * number 
            extend_smallest = smallest_ending_here * number 
        

            #check what the new largest is 
            new_largest = max(use_number_alone , extend_largest , extend_smallest )
            new_smallest = min(use_number_alone, extend_largest , extend_smallest)

            largest_ending_here = new_largest
            smallest_ending_here = new_smallest

            best_here = max(best_here , new_largest)
    
        return best_here
        

