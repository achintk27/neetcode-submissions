class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        #just like decode ways we use a dict to strore if string from that index onwards can be split into words in dictonary 
        memo = {}

       # we write a function that will help tell us if the string starting from this index can ebe split to match a word in the dictonary 
        def can_break_from_this_index(index):
            
            #base case : if we reach the end of the string , we have found and checked all
            if index == len(s) :
                return True

            
            #check if the index is already in the memo , just use that 
            if index in memo : 
                return memo[index]
            
            #if its not , then we check if starting here the string is in the dictonary 
            for word in wordDict : 
                if s.startswith(word , index) :

                    #if the string starting her does match the word in the dict , we need need to check the index that starts after this word id over 
                    next_index = index + len(word)


                   #check same for next_index also , we need to check for all indexes
                    if can_break_from_this_index(next_index) :
                        memo[next_index] = True 
                        return True
                    
            
            #if not , exit the loop and return false 
            memo[index] = False 
            return False 
        
        return can_break_from_this_index(0)
                    
                   







