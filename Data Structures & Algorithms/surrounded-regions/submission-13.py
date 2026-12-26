class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        rows, cols = len(board), len(board[0])
        """

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != 'O':
                return
            board[r][c] = 'T'
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)

        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)     

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] ='X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'  
        """

        q = deque()
        for r in range(rows):
            if board[r][0] == 'O':
                q.append((r,0))
                board[r][0] = 'T'
            if board[r][cols - 1] == 'O':
                q.append((r,cols - 1))
                board[r][cols - 1] = 'T'

        for c in range(cols):
            if board[0][c] == 'O':
                q.append((0,c))
                board[0][c] = 'T'
            if board[rows - 1][c] == 'O':
                q.append((rows - 1, c))
                board[rows - 1][c] = 'T'

        direction = [(1,0), (-1,0), (0,1), (0,-1)]        

        while q:
            r,c = q.popleft()
            for dr, dc in direction:
                nr, nc = r + dr, c + dc   
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 'O':
                    q.append((nr,nc))
                    board[nr][nc] = 'T'

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'T':
                    board[r][c] = 'O'
                elif board[r][c] == 'O':
                    board[r][c] = 'X'                                                
        