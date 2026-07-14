class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [nums[0]]
        max_val = nums[0]

        for i in range(1, len(nums)):
            val =max(dp[-1] + nums[i], nums[i])
            max_val = max(val, max_val)
            dp.append( val)

        return max_val