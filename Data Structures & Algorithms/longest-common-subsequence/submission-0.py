class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        #classic dynamic programming problem : Google 
        #very simple , we will have a matrix LCS 
        # LCS[i , j] will be filled such that if A[i] = B[j] then the LCS[i , j] will be 1 + LCS[i-1 , j-1] , simple put : its 1 + previos diagonal

        #if A[i] != B[j] then LCS[i , j] is max(LSC[i-1 , j] , LCS[i , j-1]) simple put its the max of previos row in the same col and previos col in same row. 
        #finally where ever the ans in the matrix is got from a diagonal chars at those indexes make up the answer


        rows = len(text1)
        cols = len(text2)

        #we start by filling the entire matrix with 0 
        LCS = [[0] * (cols + 1) for _ in range(rows+1)] # [0] * (cols + 1) - creates 1 row with all 0 and for _ in range(rows+1) repeats it for all the rows

        for i in range(1, rows + 1) :
            for j in range(1 , cols+1) :

                #check if the chars match , the value in the matrix is 1 + top left diagonal
                if text1[i - 1] == text2[j - 1] :
                    LCS[i][j] = 1 + LCS[i-1][j-1]
                
                #if the chars dont match , then its max of previos row in the same col and previos col in same row. 
                else :
                    LCS[i][j] = max(LCS[i-1][j] , LCS[i][j-1])

        
        return LCS[i][j]
                







        