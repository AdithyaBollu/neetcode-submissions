class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        dist_map = {}


        def bfs (grid, row, col):
            directions = [(1,0), (0,1), (-1,0), (0,-1)]
            queue = [(row, col, 0)]
            visited = []
            while queue:
                r, c, d = queue.pop(0)

                for dx,dy in directions:
                    if r+dx >= len(grid) or r + dx < 0 or c+dy >= len(grid[0]) or c+dy < 0:
                        continue
                    
                    tr = r+dx
                    tc = c+dy

                    if grid[tr][tc] != -1 and grid[tr][tc] != 0:

                        if grid[tr][tc] == INF:
                            grid[tr][tc] = d+1
                            
                            if (tr, tc) not in visited:
                                queue.append((tr,tc,d+1))
                                visited.append((tr,tc))
                        else:
                            if grid[tr][tc] > d+1:
                                grid[tr][tc] = d+1
                            
                            if (tr, tc) not in visited:
                                queue.append((tr,tc,d+1))
                                visited.append((tr,tc))

        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    bfs(grid, i, j)
        
        # return grid
                
                