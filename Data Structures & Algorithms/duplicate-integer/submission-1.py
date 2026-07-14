class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        myhash = {}

        for num in nums:
            if num not in myhash:
                myhash[num] = 1
            else:
                return True
        
        return False
        