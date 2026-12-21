class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(starts: list[tuple[int, int]]) -> set[tuple[int, int]]:
            q = deque(starts)
            visited = set(starts)
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and (nr, nc) not in visited
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        visited.add((nr, nc))
                        q.append((nr, nc))
            return visited

        pacific_starts = [
            (r, c) for r in range(rows) for c in range(cols) if r == 0 or c == 0
        ]
        atlantic_starts = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if r == rows - 1 or c == cols - 1
        ]

        pacific_visited = bfs(pacific_starts)
        atlantic_visited = bfs(atlantic_starts)

        return [[r, c] for r, c in (pacific_visited & atlantic_visited)]
