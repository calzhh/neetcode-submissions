class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        table = {}

        for i in range(len(nums)):
            if nums[i] in table:
                table[nums[i]] += 1
            else:
                table[nums[i]] = 1
        
        lst = list(table.keys())
        lst = sorted(table.keys(), key=table.get, reverse=True)
        return lst[:k]