class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        res = 0
        left = 0
        right = n-1

        while left < right:
            hl  =heights[left]
            hr = heights[right]
            area = min(hl, hr) * (right - left)
            res = max(area, res)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return res