class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        if not grid:
            return -1
        rows, cols = len(grid), len(grid[0])
        q = deque()
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1
        
        if fresh == 0:
            return 0

        time = 0
        while q:
            time += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                direction = [(1,0), (-1,0), (0,1), (0,-1)]
                for rd, rc in direction:
                    nr, nc = r + rd, c + rc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        fresh -= 1
                        grid[nr][nc] = 2
                        q.append((nr, nc))   
                    if fresh == 0:
                        return time
        return -1                             