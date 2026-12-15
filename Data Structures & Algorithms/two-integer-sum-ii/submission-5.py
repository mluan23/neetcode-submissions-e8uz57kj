class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted in non-descending 
        # we can do a two ptr solution
        n  = len(numbers)
        low = 0
        high = n  -1

        while True:
            res = numbers[low] + numbers[high]
            if  res == target:
                return [low+1, high+1]
            elif res < target:
                low += 1
            else:
                high -= 1
        return []