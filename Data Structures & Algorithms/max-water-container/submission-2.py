class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        start = 0
        end = len(heights)-1

        max_area = 0
        while start < end:
            height1 = heights[start]
            height2 = heights[end]

            area = 0
            if height1 < height2:
                area = height1 * (end-start)
                max_area = max(max_area, area)
                start += 1
            else:
                area = height2*(end-start)
                max_area = max(max_area, area)
                end -= 1
        
        return max_area
    