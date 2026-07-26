class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0

        n = len(s)
        dp = [0] * (n+1)

        dp[0] = 1
        dp[1] = 1
        
        def valid(char):
            return 1 <= int(char) <= 9 

        def valid_two(char):
            return 10 <= int(char) <= 26
        for i in range(2, n+1):
            if valid(s[i-1]):
                dp[i] += dp[i-1]
            if valid_two(s[i-2:i]):
                dp[i] += dp[i-2]

        print(dp)
        return dp[n]