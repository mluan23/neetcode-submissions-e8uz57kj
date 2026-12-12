class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # in order to find an anagram, they must have the 
        # same count of letters
        anagrams = dict()

        for s in strs:
            counts = [0] * 26
            for c in s:
                counts[ord(c) - ord('a')] += 1
            w = tuple(counts)
            if w not in anagrams:
                anagrams[w] = [s]
            else:
                anagrams[w].append(s)
        return list(anagrams.values())