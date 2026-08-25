class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * (n)

        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if dp[i] < (dp[j] + 1):
                        dp[i] = dp[j] + 1 
        print(dp)
        return max(dp)