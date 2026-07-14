class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        

        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)
        
        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)

            print(x, y)
            if x < y:
                heapq.heappush(heap, -(y-x))
        
        return -heap[0] if heap else 0


        # [6,4,3,2,2]
        # [3,2,2,2]
        # [2,2,1]
        # 

