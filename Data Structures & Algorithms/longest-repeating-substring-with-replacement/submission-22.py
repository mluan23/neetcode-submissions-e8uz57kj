class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # i mean i kinda know the answer is why this isnt great but
        # intuitively when you see this problem, you'd want
        # to replace the char that shows up the least
        # as for why that even works? i dont quite understand

        # it also doesnt matter what the character is, only
        # the count of the character

        # what do we know
        # we can use k replacements
        # that essentially makes k a boundary for the num replacements
        counts = dict()

        left = 0
        right = 0

        max_len = 0

        while right < len(s):
            # right gets counted every iter
            counts[s[right]] = counts.get(s[right],0) + 1
            # we want maximum to know how much we got here
            # then we have to replace every other character
            # within the window
            # the number of characters we need to replace
            # is going to be, window length - maximum count
            # therefore we use right - left + 1 - maximum count
            # if num characters we need to replace is <= k, then valid
            maximum = max(counts.values()) 
            # print(maximum, right, left)
            # we need to check if this window is valid
            if right - left + 1 - maximum <= k:
                max_len = max(max_len, right-left+1)
            else:
                # this means invalid, so shift left in
                counts[s[left]] = counts.get(s[left])-1
                left += 1
            right += 1

        return max_len




