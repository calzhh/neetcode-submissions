class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        total = 0 
        index = 0 
        for i in range(len(gas)-1):
            total += (gas[i] - cost[i])
            if total <= 0:
                total = 0 
                index = i + 1

        return index