class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        index = 0
        def dfs(row, col, index):
            if row >= len(board) or row < 0 or col >= len(board[0]) or col < 0:
                return False

            if board[row][col] != word[index]:
                return False

            if index == len(word) - 1:
                return True
            
            
            temp = board[row][col]
            board[row][col] = "#"

            found = (dfs(row + 1, col, index + 1) or
            dfs(row - 1, col, index + 1) or
            dfs(row, col - 1, index + 1) or
            dfs(row, col + 1, index + 1) )

            board[row][col] = temp
            
            return found
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(r, c, 0):
                    return True
        return False