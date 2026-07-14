class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        r = len(matrix)
        c = len(matrix[0])
        bot_r = 0
        top_r = r - 1  # inclusive upper bound

        while bot_r <= top_r:  # <= since both bounds are inclusive
            mid_r = (bot_r + top_r) // 2
            if target == matrix[mid_r][0] or target == matrix[mid_r][c-1]:
                return True
            if matrix[mid_r][0] <= target <= matrix[mid_r][c-1]:
                # target must be in this row if it exists
                r = mid_r
                break
            elif target > matrix[mid_r][c-1]:
                bot_r = mid_r + 1
            elif target < matrix[mid_r][0]:
                top_r = mid_r - 1

        

        row = r
        if row >= len(matrix):  # guard against out of bounds
            return False
        bot_c, top_c = 0, c - 1

        while bot_c <= top_c:
            mid_c = (bot_c + top_c) // 2
            if target == matrix[row][mid_c]:
                return True
            elif target > matrix[row][mid_c]:
                bot_c = mid_c + 1
            else:
                top_c = mid_c - 1

        return False