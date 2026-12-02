class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = dict()
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        # freqs = dict()
        # for i in range(1,len(nums)+1):
        #     freqs[i] = []

        # so we can try to use the max heap first. how could a max heap be used here tho?
        # i dont actually think it can be used. so lets use min 
        # min heap means topmost element is smallest
        # therefore, we push k elements to the heap.
        # every time we encounter an element that is larger (meaning has higher freq) we 
        # just pop off the min element and push the new one on. and we do that for every 
        # element essentially
        heap = []
        for key, val in counts.items():
            if len(heap) < k:
                heapq.heappush(heap, (val, key))
            else:
                # print(heap)
                # print(heap[0], val)
                if val > heap[0][0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, (val,key))

        res = []
        for e in heap:
            res.append(e[1])
        return res