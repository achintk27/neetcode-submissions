class Solution:
    def checkValidString(self, s: str) -> bool:
        
        #we just maintain 2 variables fewest_open and most_open 
        # this is because * can be treated as "(" or ")" or empty
        #every time we encounter * we need to account for both

        fewest_open = 0 
        most_open = 0 

        for char in s : 

            #if we encounter "(" increment most and fewest open 
            if char == "(" :
                fewest_open += 1
                most_open += 1 
            
            #if we encounter ")" decrement most and fewest open 
            elif char == ")" :
                fewest_open -= 1
                most_open -= 1 

            
            #if we encounter * we need to decrement fewest_open and increment most_open
            else :
                fewest_open -= 1 
                most_open += 1 
            

            #the most_open can never be < 0 , this would mean we can never have equal open and close , cause in the most generous of distribution also no of open < 0 
            if most_open < 0 : 
                return False
            

            fewest_open = max(fewest_open , 0)
        
        return fewest_open == 0 
                

