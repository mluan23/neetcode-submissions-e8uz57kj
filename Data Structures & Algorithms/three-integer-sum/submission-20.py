class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # a naive way to do this is to do a triple nested for loop
        # obviously we dont want to do that
        # instead we can do a sort.
        # we can sort them, then use a two pointer approach.
        # given that the would be sorted
        # num[i] + nums[j] + nums[k] = 0
        # therefore nums[i] + nums[j] = -nums[k]
        res = []
        # rset = set()
        nums.sort()
        n = len(nums)
        for i in range(n-1, 1, -1):
            if i < n - 1 and nums[i] == nums[i + 1]:
                continue
            l = 0
            r = i - 1
            target = -nums[i]
            while l < r:
                nl = nums[l]
                nr = nums[r]
                if nl + nr < target:
                    l += 1
                elif nl + nr > target:
                    r -= 1
                else:
                    # == target
                    ans = [nl, nr, nums[i]]
                    res.append(ans)

                    l +=1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
        return res
                    
                

        