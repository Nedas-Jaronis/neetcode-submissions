class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        q = deque()
        fresh = 0
        minutes = 0
        directions = [(1,0), (-1,0), (0, 1), (0, -1)]
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
                else:
                    continue
        
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                for direction in directions:
                    nr, nc = r + direction[0], c + direction[1]
                    if nr >= 0 and nr < ROWS and nc >= 0 and nc < COLS and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
            minutes += 1
        if fresh > 0:
            return -1
        return minutes
