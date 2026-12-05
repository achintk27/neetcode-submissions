class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        #main idea is we start at center of a substring and look at the the left and right letter. This works for odd char substring , for even char we use center and center + 1. 

        #we define 2 variables best_start to give us the position of the 1st letter that is part of longest substring and best_length that gives us the length of the longest Palindrimic substring 

        best_start = 0 
        best_length = 0 

        def find_palindrome(left , right) :

            nonlocal best_start , best_length #because it needs to change outside the func

            #we look at left and right 
            while left >= 0 and right < len(s) and s[left] == s[right] :
                length = right - left + 1 

                
                #if the length > best_length , update the best_length and the best_start 
                if length > best_length : 
                    best_length = length 
                    best_start = left 
                
                #if length < best_length , we expand our check by looking at next left and right with same center to check if the palindrome expands further
                left -= 1 
                right += 1

            
        for center in range(len(s)) :

            #we need to stat by checking for both odd char substring and even char substring 
            find_palindrome(center , center)
            find_palindrome(center , center + 1)

            
        return s[best_start: best_start + best_length]




