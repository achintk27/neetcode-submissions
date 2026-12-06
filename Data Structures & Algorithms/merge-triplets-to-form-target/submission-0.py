class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:


        #initially create an array matched having all false 
        matched = [False , False , False]

        for triplet in triplets : 
            
            # if the value is > target , it can never be lowered since we take max of the values in the 2D array
            if (triplet[0]> target[0] or 
                triplet[1]> target[1] or
                triplet[2]> target[2]) :
                continue 

            
            #now check if the value of the triplet = value in the target 
            for position in range(3) :
                if triplet[position] == target[position] :
                    matched[position] = True 
            
        
        return all(matched)

            





        