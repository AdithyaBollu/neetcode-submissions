class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = []
        def search(row, col, word, visited=[]):
            directions = [(1,0), (-1,0), (0,1), (0,-1)]
            if len(word) == 0:
                return True
            count = 0
            print(visited)
            for dx, dy in directions:
                if row+dx < 0 or row+dx >= len(board) or col+dy < 0 or col+dy >= len(board[0]):
                    continue
                if (row+dx, col+dy) not in visited:
                    if word[0] == board[row+dx][col+dy]:
                        if len(word) == 1:
                            return 1
                        
                        count += search(row+dx, col+dy, word[1:], visited + [(row+dx, col+dy)])
            
            return count
                    

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == word[0]:
                    if search(i,j, word[1:], [(i, j)]):
                        return True

        return False
