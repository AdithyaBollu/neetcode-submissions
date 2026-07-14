class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        dp = [nums[0]]
        max_val = nums[0]

        for i in range(1, len(nums)):
            max_val = max(dp[-1] + nums[i],nums[i], dp[-1], max_val)
            dp.append(max(dp[-1] + nums[i], nums[i]))

        return max_val