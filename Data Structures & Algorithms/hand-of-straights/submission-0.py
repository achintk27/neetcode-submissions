class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        #first check if the hand can be divided equally to the groupsize
        if len(hand) % groupSize != 0 :
            return False 
        
        #we need to store how many unused copies of each value are present. Its easier to have it sorted 
        remaining = Counter(hand)
        
        #iterate through the remaining , ensuring start value is always the smallest 
        for start in sorted(remaining) :

            #as long as there is more than 1 copy of a value , make a new group with that 
            while remaining[start] > 0 :

                #iterate through the numbers that will make up the group
                for value in range(start , start + groupSize) :

                    if remaining[value] == 0 :
                        return False 

                    remaining[value] -=1 
            
        
        return True 



        

        
        
