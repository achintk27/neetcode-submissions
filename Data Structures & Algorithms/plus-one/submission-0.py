class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

         #we can solve this by using a 1 pointers i , i starts from last value of the array , if i = 9 , then , we need to increment all values of the array and last should become 0. So i increment all values by 1 else , increment last value by 1. 

        #edge case 1 :  if last value is 9 , and there is someother value in the middle thats also 9 , we need to increment carry properly. 

        #edge case 2 : if last value is 9 , and 2st value is 1 , 2 .. or whatever and it doesnt need to move to next hundreds or tens digit , we need to find a way to retain that digit. eg : A[1 , 4 , 9] must become A[1 , 5 , 0]
        
        for i in range(len(digits) - 1 , -1 , -1) :
            if digits[i] < 9 : 
                digits[i] += 1 
                return digits
            
            digits[i] = 0 
        
         #takes care of edge cases , if we dont get any val < 9 , then all values are 0 and finally we add 1 to the entire array
        return [1] + digits