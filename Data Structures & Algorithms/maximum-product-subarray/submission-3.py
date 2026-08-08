class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxCur, minCur = 1, 1

        res = max(nums)

        for i in range(len(nums)):
            tmp = maxCur * nums[i]
            maxCur = max(nums[i] * maxCur, nums[i] * minCur, nums[i])
            minCur = min(tmp, nums[i] * minCur, nums[i])

            res = max(res, maxCur)

        return res