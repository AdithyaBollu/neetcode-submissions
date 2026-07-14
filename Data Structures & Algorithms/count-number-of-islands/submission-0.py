class Solution:
    def dfs(self,grid, row, col):
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]


        rows, cols = len(grid), len(grid[0])

        stack = [(row, col)]

        while stack:
            row, col = stack.pop()
            if col >= cols or row >= rows or col < 0 or row < 0 or grid[row][col] != "1":
                continue
            
            grid[row][col] = "0"

            for dr, dc, in directions:
                stack.append((row+dr, col+dc))


        
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = []

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    self.dfs(grid, i, j)
                    count += 1
                    print(grid)

        return count


                