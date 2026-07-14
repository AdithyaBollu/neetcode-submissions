class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows_hash = {}
        columns_hash = {}
        squares_hash = {}

        for i in range(len(board)):
            rows_hash[i] = []
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue
                # Check Rows
                if board[i][j] in rows_hash[i]:
                    return False
                rows_hash[i].append(board[i][j])

                # Check cols
                if j in columns_hash:
                    if board[i][j] in columns_hash[j]:
                        return False
                    else:
                        columns_hash[j].append(board[i][j])
                else:
                    columns_hash[j] = [board[i][j]]
                
                # check square

                index = (i // 3) * 3 + (j // 3)
                if index in squares_hash:
                    
                    if board[i][j] in squares_hash[index]:
                        return False
                    else:
                        squares_hash[index].append(board[i][j])
                else:
                    squares_hash[index] = [board[i][j]]
        
        return True

                