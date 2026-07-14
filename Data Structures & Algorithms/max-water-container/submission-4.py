class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1

        max_area = 0

        while l < r:
            h1 = heights[l]
            h2 = heights[r]
            
            print(max_area)
            if h1 < h2:
                max_area = max(max_area, h1*(r-l))
                l += 1
            else:
                max_area = max(max_area, h2 *(r-l))
                r -= 1



        return max_area