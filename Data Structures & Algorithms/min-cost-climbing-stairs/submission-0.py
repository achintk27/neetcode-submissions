class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        #since we can start from step 1 or step 0 , cost to reach to step 0 or step 1 = 0 
        two_steps_back = 0 # at pos 0
        one_step_back = 0 # at pos 1


        for step in range(2 , len(cost)+ 1) :

            #we can climb 1 step or 2 steps so cost will be whichver is minimum of the 2 
            current_cost = min(one_step_back + cost[step - 1] ,two_steps_back + cost[step - 2])

            #set the variables for caliculating next step cost
            two_steps_back = one_step_back 
            one_step_back = current_cost


        return one_step_back