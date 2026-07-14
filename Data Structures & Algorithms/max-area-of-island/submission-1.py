class Solution:
    def dfs(self,grid, row, col):
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]


        rows, cols = len(grid), len(grid[0])

        stack = [(row, col)]

        count = 0
        while stack:
            row, col = stack.pop(0)
            if col >= cols or row >= rows or col < 0 or row < 0 or grid[row][col] != 1:
                continue
            
            grid[row][col] = 0
            count += 1

            for dr, dc, in directions:
                stack.append((row+dr, col+dc))

        return count

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        max_count = 0
        print("hi")
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    count = self.dfs(grid, i, j)

                    print(count)
                    if max_count < count:
                        max_count = count
        
        return max_count