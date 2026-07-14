class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]
        n = len(nums)
        res = []
        for i in range(1, len(nums)):
            left.append(nums[i-1] * left[i-1])
        
        right = [0] * n
        right[n-1] = 1
        for j in range(n-2, -1, -1):
            right[j] = nums[j+1] * right[j+1]
        
        for i in range(n):
            res.append(left[i] * right[i])
        
        return res

      




# [1, 2,4,6]

# left = [1, 1, 2, 8]
# right = [48, 24, 6, 1]

# res = [48, 24, 6, 1]

# [1, 2, 8, 48]
