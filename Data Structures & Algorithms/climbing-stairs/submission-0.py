class Solution:
    def climbStairs(self, n: int) -> int:

        #there are only 2 ways to reach any position n 
        #we either look 1 step and came from step n - 1 or 
        #we took 2 steps and came from step n - 2

        #total no of ways to reach n = ways(n - 1) + ways(n-2)

        if n <= 2 :
            return n 
        
        #we start assuming 2 
        two_steps_back = 1 # ways to reach step 1
        one_step_back = 2 # ways to reach step 2

        for step in range(3 , n+1) :
            
            #total no of ways to reach n = ways(n - 1) + ways(n-2)
            current = one_step_back + two_steps_back

            #we need to update , for next number 
            two_steps_back = one_step_back #ways to reach step 2 
            one_step_back = current #ways to reach step 3 in our example 
        
        return one_step_back

        