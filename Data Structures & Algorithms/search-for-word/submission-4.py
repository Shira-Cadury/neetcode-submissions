class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c, k):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or board[r][c] != word[k]:
                return False
            if k == len(word) - 1:
                return True    
            temp = board[r][c]
            board[r][c] = '#'
            res = (
                dfs(r + 1, c, k + 1) or
                dfs(r - 1, c, k + 1) or
                dfs(r, c + 1, k + 1) or
                dfs(r, c - 1, k + 1)
            )     
            board[r][c] = temp
            return res
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        return False                
        