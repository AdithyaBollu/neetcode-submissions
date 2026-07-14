class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        def recu(i):
            max_val = 0

            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            
            max_val = max(max_val, nums[i]+recu(i+2), recu(i+1))
            memo[i] = max_val
            return max_val
        
        return recu(0)