class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # good this one i dont acutally remember the algorithm
        # ok so first of all, we're essentially jsut trying to look for
        # if we look inside a given window if there is an
        # anagram for a given word
        # we should essentially cap it at the length of s1
        # because it needs to be contiguous
        # im pretty sure you only ever need to care about a substring
        # thats the exact length of the s1. if a permutation exists
        # then it stands to reason it can be done minimally
        # the condition to do that exactly?
        # first have your classic left and right
        # count the frequencies for s1
        # we can just find all permutations of that given length
        # and then we can just check all of them if they are the same
        if len(s1) > len(s2):
            return False

        cs1 = [0] * 26
        cs2 = [0] * 26

        for i in range(len(s1)):
            cs1[ord(s1[i]) - ord('a')] += 1
            cs2[ord(s2[i]) - ord('a')] += 1

        if cs1 == cs2:
            return True

        left = 0
        for right in range(len(s1), len(s2)):
            cs2[ord(s2[right]) - ord('a')] += 1
            cs2[ord(s2[left]) - ord('a')] -= 1
            left += 1
            if cs1 == cs2:
                return True

        return False

            