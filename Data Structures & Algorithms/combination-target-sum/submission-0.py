class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        combs = []
        def getCombinations(target, res=[], tempnums=[]):
            
            print(res)
            if sum(res) == target:
                if res not in combs:
                    combs.append(res[:])
                return
            if sum(res) > target or len(tempnums) == 0:
                return
            
            getCombinations(target, res+[tempnums[0]], tempnums)
            getCombinations(target, res, tempnums[1:])
        
        getCombinations(target, [], nums)
        return combs
