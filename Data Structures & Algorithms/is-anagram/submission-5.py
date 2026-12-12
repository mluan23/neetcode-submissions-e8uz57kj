class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # in order to see if a string is anagram
        # they just need same character counts.
        counts = [0] * 26
        c2 = [0] * 26
        for c in s:
            counts[ord(c) - ord('a')] += 1
        for c in t:
            c2[ord(c) - ord('a')] += 1
        
        return counts == c2