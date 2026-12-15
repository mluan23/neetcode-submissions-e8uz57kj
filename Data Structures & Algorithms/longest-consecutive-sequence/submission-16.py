class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starts = set()
        nset = set(nums)

        for i in nset:
            if i-1 not in nset:
                starts.add(i)
        
        longest = 0
        for start in starts:
            length = 1
            s = start
            while s + 1 in nset:
                s += 1
                length += 1
            longest = max(length, longest)
        return longest