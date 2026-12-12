class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # i would like to do this one in heap style. top k
        # kinda problems are usually pretty easy tho to use heap.

        counts = defaultdict(int)

        for n in nums:
            counts[n] += 1
        
        # if we want top k freq elems then we should do a min heap
        # where we look at the min elem, if the cur val is greater
        # then we trash that and put the cur val in 
        min_heap = []
        for key, val in counts.items():
            if len(min_heap) < k:
                heapq.heappush(min_heap, (val, key))
            else:
                # if our candidate val has higher freq than the 
                # cur minimum, it means we want the candidate value
                if val > min_heap[0][0]:
                    heapq.heappop(min_heap)
                    heapq.heappush(min_heap, (val, key))
        res = []
        for e in min_heap:
            res.append(e[1])
        return res
        