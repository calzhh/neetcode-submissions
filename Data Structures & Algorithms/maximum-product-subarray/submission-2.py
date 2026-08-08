class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # 2 items [4, 2]
        # current product is first element 
        # if both > 0 -> * is strictly better 
        # [-4, 2]
        # if left one is < 0, take the second element
        # [4, -2]
        # if right one is < 0, take the first element 
        # doesn't need to track how many elements used or the actual subarray so just multiply it either way and track it as 1st element? 

        # dp[i] = max(dp[i-2], dp[i-1], dp[i-1] * dp[i-2])

        if len(nums) == 1:
            return nums[0]
        maxi = nums[0]
        mini = nums[0]
        res = nums[0]
        global_max = res
        for i in range(1, len(nums)):
            one = nums[i]
            two = nums[i] * maxi
            three = nums[i] * mini
            maxi = max(one, two, three)
            mini = min(one, two, three)
            res = max(res, maxi)

        return res