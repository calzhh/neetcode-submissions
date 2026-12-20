class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        maxi = nums[0] 
        current_sum = 0 

        for num in nums:
            current_sum = max(current_sum + num, num)
            maxi = max(current_sum, maxi)

        return maxi 