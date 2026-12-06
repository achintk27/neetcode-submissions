class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        total_balance = 0
        tank = 0
        candidate = 0 

        #we try starting at a gas station , calculate wheather its possible to visit all 
        # we dont need to check full for all stations , at any point if tank gets empty , just try starting from next station 

        for station in range(len(gas)) :

            #check what is the gain after completing 1 trip to next station
            gain = gas[station] - cost[station]

            total_balance += gain
            tank += gain
        
            #if tank is empty during any trip , just start from next station
            if tank < 0 :
                candidate = station + 1 
                tank = 0
        

        #if its impossible return -1
        if total_balance < 0:
            return -1
        
        return candidate

        