class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        differences = {}

        for i in range(len(numbers)):
            diff = target - numbers[i]
            if numbers[i] in differences:
                return [differences[numbers[i]]+1, i+1]
            differences[diff] = i
        
        return []

