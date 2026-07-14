class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        dp = [nums[0]]
        max_sum = nums[0]
        for i in range(1, len(nums)):
            max_sum = max(dp[-1] + nums[i], nums[i], dp[-1], max_sum)
            dp.append(max(dp[-1] + nums[i], nums[i]))
        
        return max_sum
        # nums = [-2,1,-3,4,-1,2,1,-5,4]
        # dp =   [-2,1,-2,4,3,5,6,]