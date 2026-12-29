class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []

        nums.sort()
        n = len(nums)

        # fix smallest element
        
        for i in range(n-2):
            # if the smallest element is ever greater than 0
            # then we can never be = 0
            if nums[i] > 0:
                break
            # stop duplicates
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l = i+1
            r = n - 1
            while l < r:
                ans = nums[l] + nums[r] + nums[i]
                if ans < 0:
                    l += 1
                elif ans > 0:
                    r -= 1
                else:
                    res.append([nums[l], nums[r], nums[i]])
                    l += 1
                    r -= 1
                    # while l < r and nums[l] == nums[l-1]:
                    #     l += 1
                    # while l < r and nums[r] == nums[r+1]:
                    #     r -= 1
        return res
