class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we know that target - nums[j] = nums[i]
        # therefore at each iteration, we just essentially need 
        # to check
        prev = dict()

        for i in range(len(nums)):
            if target - nums[i] in prev:
                return [prev[target-nums[i]], i]
            prev[nums[i]] = i
        return []

