class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        #the total sum of all the numbers has to be even , since we need 2 sets that give us that total. if total = 10 , we can get 5 and 5. if total = 11 , we cant get 5.5 and 5.5
        
        total = sum(nums)

        if total % 2 == 1 :
            return False
            
        target = total // 2 

        #we use a set to store all possible sums we have so far #eg : [1,2,3,4] at index 2 we can have {0 , 1 , 2 , 3}
        possible_sums = {0} # before starting the value = 0 

        for number in nums :

            #we will clone the possible sum and create a new set updated_sum , here we will check the sum we get when we take a new value and add with all individual values in possible sum , if the sum > target we dont add it to updated sum. 
            updated_sum = set(possible_sums)


            for current_sum in possible_sums : 
                
                #check what the new sum will be when we add the value with all values in possible sum
                new_sum = current_sum + number 

                if new_sum <= target :
                    updated_sum.add(new_sum)
            
            possible_sums = updated_sum

            if target in possible_sums :
                return True

        
        return target in possible_sums



        

        