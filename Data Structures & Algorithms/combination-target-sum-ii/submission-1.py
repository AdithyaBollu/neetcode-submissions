class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        combs = []
        def getCombinations(target, res=[], tempnums=[]):
            if sum(res) == target:
                res = sorted(res)
                if res not in combs:
                    combs.append(res)
                return
            if sum(res) > target or len(tempnums) == 0:
                return
            
            res.append(tempnums[0])
            getCombinations(target, res, tempnums[1:])
            
            # Bakctrack
            res.pop()

            # Explore other options
            getCombinations(target, res, tempnums[1:])
        
        getCombinations(target, [], candidates)
        return combs