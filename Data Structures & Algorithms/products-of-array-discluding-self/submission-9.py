class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # when you are trying to find everything except self,
        # where you have to do for every elem
        # it seems like look at the left and right of the elm is
        # good, threfore why we use the pre and postfix array

        n = len(nums)
        pre = [1] * n
        post = [1] * n
        for i in range(1, n):
            pre[i] = pre[i-1] * nums[i-1]
        
        for i in range(n-2, -1, -1):
            post[i] = post[i+1] * nums[i+1]
        
        res = [0] * n
        for i in range(n):
            res[i] = pre[i] * post[i]
        
        return res