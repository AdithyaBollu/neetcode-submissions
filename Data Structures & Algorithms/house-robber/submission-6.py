class Solution:
    def rob(self, nums: List[int]) -> int:
        
        dp = [0] * (len(nums)+1)

        for num in nums:
            dp.append(max(dp[-1], dp[-2] + num))
        
        print(dp)
        return dp[-1]
            

            

[3, 4, 6, 3, 9,  7,  5,  7,  3,  4,  5,  2,  8,  6]








[1, 4, 7, 7, 16, 16, 21, 23, 24, 27, 29, 29, 37, 37]