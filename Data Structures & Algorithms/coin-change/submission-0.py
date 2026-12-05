class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        #we define the impossible amount first 
        impossible = amount + 1

        #create a list that will store fewest coins needed for each amount in the coins
        #initally they all contain impossible amount we then swap with min needed for each 
        fewest_coins = [impossible] * (amount+1)
        fewest_coins[0] = 0 

        
        #iterate through the coins to find the min coins needed to get target 
        for target in range(1, amount + 1) :
            for coin in coins : 

                #if the value of coin < target calculate the remaining amount 
                if coin <= target : 
                    remaining = target - coin 

                    fewest_coins[target] = min(fewest_coins[target], 1 + fewest_coins[remaining])

            
        if fewest_coins[amount] == impossible :
            return -1 
        

        return fewest_coins[amount]


                

