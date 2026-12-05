class Solution:
    def numDecodings(self, s: str) -> int:

        #impt prob asked by amazon 
        #Any int by itself except 0 can be taken by itself 

        #create a dictonary that stores all the possible ways we have caliculated so far
        #key is the index and value is number of ways to decode from that pos onwards
        memo = {}

        def dfs(i) :

            #base case : if the i = len(s) we have reached the end of the string and decoded all 
            if i == len(s) :
                return 1
            

            #a decoding cant start with 0 , 0 cant be a single digit 
            if s[i] == "0" :
                return 0
            
            
            #if the value is already in memo resue to see how many ways the letters from there onward can be decoded 
            if i in memo : 
                return memo[i]
            

            # we have 2 choises to decode , use 1 number or 2 
            #choise 1: use a single digit 
            ways = dfs(i + 1) # i is initally 0 ( index 0 ) and we decode i + 1 seperately

            
            #choise 2 : use 2 digits , make sure its a valid 2 digit number 
            if i + 1 < len(s) and 10 <= int(s[i: i+ 2]) <= 26 :
                ways += dfs(i+2) # we use i and i + 1 together and decode i + 2 seperate
            
            memo[i] = ways
            return ways

        

        return dfs(0)


            


        
        
