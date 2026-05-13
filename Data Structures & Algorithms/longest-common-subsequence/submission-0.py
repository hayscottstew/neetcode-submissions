class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        ## two sub problem outcomes: char matches, or doesnt
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
        
        ## start from bottom right of matrix
        for i in range(len(text1) -1, -1, -1):
            for j in range(len(text2) -1, -1, -1):
                ## chars match
                if text1[i] == text2[j]:
                    ## add one to the diagonal
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                ## chars no match
                else:
                    ## find max value to the right and value below
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])
        return dp[0][0]

## Time & Space Complexity: O(n * m): n = len of str1, m = len of str2