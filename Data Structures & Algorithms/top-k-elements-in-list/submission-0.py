class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}

        for num in nums:
            if num in freqs:
                freqs[num] += 1
            else:
                freqs[num] = 1
        
        sorted_freqs = sorted(freqs, key=lambda x: freqs[x], reverse=True)

        return sorted_freqs[:k]
        