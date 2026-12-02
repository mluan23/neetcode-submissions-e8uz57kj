class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # so this can be broken down into everything after and everything before the element
        # so the way we can do this is by using the prefix and postfix product
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n
        # [1, 1, 2, 8]
        # [48, 24, 6, 1]
        for i in range(1,n):
            prefix[i] = prefix[i-1] * nums[i-1]
        for i in range(n-2, -1, -1):
            postfix[i] = postfix[i+1] * nums[i+1]
        res = []
        for i in range(n):
            res.append(prefix[i] * postfix[i])
        return res 
