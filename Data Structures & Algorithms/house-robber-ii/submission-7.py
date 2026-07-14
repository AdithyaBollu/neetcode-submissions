class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        memo = defaultdict(lambda: -1)
        n = len(nums)
        def recurse(i, flag):
            if i >= n or (flag and i == len(nums)-1):
                return 0
            
            if memo[(i, flag)] != -1:
                return memo[(i, flag)]
            
            memo[(i, flag)] = max(recurse(i + 1, flag), 
                                nums[i] + recurse(i+2, flag or (i == 0)))
            
            return memo[(i, flag)]
            
        print(memo)
        return max(recurse(0, True), recurse(1, False))

