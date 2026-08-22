class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in wordDict:
                previous = i - len(word)

                if dp[previous] and s[previous:i] == word:
                    dp[i] = True
                    break

        return dp[len(s)]