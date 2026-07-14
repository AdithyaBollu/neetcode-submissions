import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Negate values for max heap
        heap = [-num for num in nums]
        
        # Heapify O(n)
        heapq.heapify(heap)
        
        result = None
        for i in range(k):
            # Pop the max value and undo the negation
            result = -heapq.heappop(heap)
        return result
        
        