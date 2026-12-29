class Solution:
    def trap(self, height: List[int]) -> int:
        # so for this one what we essentially want to do
        # is to find the height at index.
        # to find that we just look at the relationship
        # for what a given square can hold
        # between a given index,
        # the amount of water it can hold is 
        # given by the minimum of the two maximal walls
        # subtracted by any block that is currently there, floored at 0
        # so first you find the maximal walls going riht
        # then teh maximal walls going left
        total = 0
        n = len(height)
        max_left = [0] * n
        max_right = [0] * n
        for i in range(1,n):
            max_left[i] = max(max_left[i-1], height[i-1])
        for i in range(n-2, -1, -1):
            max_right[i] = max(max_right[i+1], height[i+1])
        
        for i in range(n):
            total += max(0, min(max_left[i], max_right[i]) - height[i])
        return total