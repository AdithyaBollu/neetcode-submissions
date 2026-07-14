class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            print(prefix)
            products[i] = prefix
            prefix *= nums[i]
        
        print(products)
        print("====")
        suffix = 1
        for i in range(len(nums)-1, -1, -1):
            print(suffix)
            products[i] *= suffix
            suffix *= nums[i]
        
        print(products)
        
        return products
            

        return products
        