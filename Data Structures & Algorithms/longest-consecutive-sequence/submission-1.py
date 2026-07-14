class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0: return 0
        greatest_len = 1
        sorted_nums = sorted(nums)

        count = 1
        print(sorted_nums)
        for i in range(len(sorted_nums)-1):
            num = sorted_nums[i]
            next_num = sorted_nums[i+1]

            print(next_num, num)
            if next_num - num == 0:
                continue
            if next_num - num == 1:
                count += 1
                print(count)
            else:
                count = 1
            
            if count > greatest_len:
                greatest_len = count

        return greatest_len