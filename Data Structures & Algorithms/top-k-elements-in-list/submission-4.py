class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # two ways to do this one, either bucket sort or use a heap. two ways a heap could be used. max heap -> you just keep those # or with a min heap what you can do is you just keep trimming? i need to go implement all three to make sure i really understand this
        counts = dict()
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        freqs = dict()
        for i in range(1,len(nums)+1):
            freqs[i] = []

        for ke, v in counts.items():
            freqs[v].append(ke)
        res = []
        while k > 0:
            for i in range(len(nums), -1, -1):
                entries = freqs[i]
                for e in entries:
                    res.append(e)
                    k -= 1
                    print(res)
                    if k <= 0:
                        return res
        return res