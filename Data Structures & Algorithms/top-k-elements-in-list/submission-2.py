class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = {}
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1
        
        heap = []

        for key in counts:
            heapq.heappush(heap, (-counts[key], key))
        
        res = []
        i = 0
        while i < k:
            res.append(heapq.heappop(heap)[1])
            i += 1
        ''' 
        nums = [1,2,2,3,3,3], k = 2

        counts = {1:1, 2: 2, 3:3}

        heap = []
        Loop through counts
        heap.push(counts[key], key)

        res = []
        i = 0
        while i< k
            res.append(heap.pop())
        i++

        return res

        
        '''

        
        return res