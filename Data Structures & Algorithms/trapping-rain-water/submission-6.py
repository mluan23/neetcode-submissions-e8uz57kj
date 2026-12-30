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
        # so obviously this is quite slow, three different for loops
        # is there a way we can make this more optimal?
        # the slow part is that we are needing to hold our left and right
        # maxes. we are technically O(n)
        # however there are some optimizations we cna surely maek

        # how does 2 ptr work here? i know we have to process everythign right?
        # therefore you have to use both r and l ptrs?
        # well you know that the side you are processing,
        # is at least that maximum
        total = 0
        n = len(height)
        left = 0
        right = n - 1
        leftmax = 0
        rightmax = 0
        while left < right:
            leftmax = max(height[left], leftmax)
            rightmax = max(height[right], rightmax)
            if leftmax < rightmax:
                left += 1
                total += max(leftmax - height[left],0)
            else:
                right -= 1
                total += max(rightmax - height[right],0)
        return total