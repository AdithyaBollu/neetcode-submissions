class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        start = 0
        end = len(heights)-1

        areas = []
        while start < end:
            height1 = heights[start]
            height2 = heights[end]

            area = 0
            if height1 < height2:
                area = height1 * (end-start)
                areas.append(area)
                start += 1
            else:
                area = height2*(end-start)
                areas.append(area)
                end -= 1
        
        return max(areas)
    
        return areas