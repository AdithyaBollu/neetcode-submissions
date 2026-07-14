class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums)+1)]
        
        my_dict= {}

        for num in nums:
            if num in my_dict:
                my_dict[num] += 1
            else:
                my_dict[num] = 1

        for key in my_dict:
            count = my_dict[key]
            counts[count].append(key)
        
        res = []
        val_count = 0
        i = len(nums)-1
        while val_count < k:
            if len(counts[i]) > 0:
                for count in counts[i]:
                    res.append(count)
                    val_count += 1
                    if val_count >= k:
                        break
            i -=1

        
        return res