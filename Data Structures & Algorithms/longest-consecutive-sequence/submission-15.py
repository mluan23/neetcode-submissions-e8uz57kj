class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # this one you just get a set
        # then you check the ones that are starters,
        # that is they don't have one that is less than it
        # once you get the starts you just keep using those starts
        # and then record the longest one
        if not nums:
            return 0
        num_set = set(nums)
        starts =set()
        for n in num_set:
            if n-1 not in num_set:
                starts.add(n)
        res = 1
        for n in starts:
            tmp = 1
            while n+1 in num_set:
                n+=1
                tmp+=1
            res = max(res, tmp)
        return res