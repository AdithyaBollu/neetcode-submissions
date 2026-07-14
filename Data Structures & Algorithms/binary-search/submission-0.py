class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        low = 0
        high = len(nums)-1

        while low <= high:
            med = (low + high) // 2

            print(nums[med])

            if nums[med] == target:
                return med

            if nums[med] < target:
                low = med + 1
            
            if nums[med] > target:
                high = med - 1
        return -1
