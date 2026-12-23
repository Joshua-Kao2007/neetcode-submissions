class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        
        remaining = 0
        ROWS,COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
                elif grid[i][j] == 1:
                    remaining += 1
                    
        min_elapsed = 0
        dir = [(-1,0), (1,0), (0,1), (0,-1)]
        while q and remaining > 0:
            for _ in range(len(q)):
                i,j = q.popleft()
                for x,y in dir:
                    new_i,new_j = x+i, y+j
                    if new_i < 0 or new_i >= ROWS or new_j < 0 or new_j >= COLS or (new_i, new_j) in visited or grid[new_i][new_j] != 1:
                        continue
                    visited.add((new_i,new_j))
                    q.append((new_i, new_j))
                    grid[new_i][new_j] = 2
                    remaining -= 1
            min_elapsed += 1
        
        return min_elapsed if remaining == 0 else -1
        