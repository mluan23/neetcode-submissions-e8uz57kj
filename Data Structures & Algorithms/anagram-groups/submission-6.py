class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()

        char_counts = [0] * 26
        for s in strs:
            for c in s:
                char_counts[ord(c) - ord('a')] += 1
            ss = tuple(char_counts)
            if ss in anagrams:
                anagrams[ss].append(s)
            else:
                anagrams[ss] = [s]
            char_counts =[0] * 26
        return list(anagrams.values())
            