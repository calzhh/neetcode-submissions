class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0
        left_max = [0] * n
        right_max = [0] * n
        water = 0 
        
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])
            
        right_max[-1] = height[-1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])
            
        minLR = [min(left_max[i], right_max[i]) for i in range(n)]

        for i in range(n):
            water += (minLR[i] - height[i]) if (minLR[i] - height[i]) > 0 else 0
        
        return water