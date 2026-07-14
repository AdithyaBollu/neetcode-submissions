class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums    )
        res = []
        def backtrack(i, combination, t):
            if i >=n or t < 0:
                return
            if t == 0:
                res.append(list(combination))
                return

            combination.append(nums[i])
            backtrack(i, combination, t-nums[i])
            combination.pop()
            backtrack(i+1, combination, t)
        backtrack(0, [], target)
        return res