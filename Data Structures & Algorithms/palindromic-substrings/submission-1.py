class Solution:
    def countSubstrings(self, s: str) -> int:

        #we use similar technique as finding largest palindromic substring 

        count = 0 

        def find_palindrome(left , right) :

            nonlocal count 

            #check if a palindrome arrises starting from this center 
            while left >= 0 and right < len(s) and s[left] == s[right] :
                count += 1 

                left -= 1
                right+=1  

        
        #check for both odd char and even char palindrome
        for center in range(len(s)) :
            find_palindrome(center , center)
            find_palindrome(center , center + 1)
        
        return count 
            






        