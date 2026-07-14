class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-stone for stone in stones]
        
        while max_heap and len(max_heap) != 1:
            print(max_heap)
            heapq.heapify(max_heap)
            largest1 = -heapq.heappop(max_heap)
            largest2 = -heapq.heappop(max_heap)

            if largest1 != largest2:
                new = abs(largest1-largest2)
                heapq.heappush(max_heap, -new)
            

        if max_heap:
            return -max_heap[0]
        
        return 0