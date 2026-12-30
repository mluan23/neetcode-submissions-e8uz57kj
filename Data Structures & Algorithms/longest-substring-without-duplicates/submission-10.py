class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # contiguous, so sliding window
        # i feel like i fi didnt knw this i would use dp tho
        # defeinitely not a sliding window
        left = 0
        right = 0
        longest = 0
        seen = set()
        while right < len(s):
            c = s[right]
            if c not in seen:
                longest = max(right - left + 1, longest)
                seen.add(c)
                right += 1
            else:
                seen.remove(s[left])
                left += 1
        return longest