class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        ROWS,COLS = len(grid), len(grid[0])
        if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
            return -1

        i,j = 0,0
        q = deque([(i,j)])
        count = 0

        dir = [(-1,0), (-1,1), (-1,-1), (0,1), (0,-1), (1,1), (1,0), (1,-1)]
        visit = set()
        visit.add((i,j))

        while q:
            count += 1
            for _ in range(len(q)):
                coor_i,coor_j = q.popleft()
                if coor_i == ROWS-1 and coor_j == COLS-1:
                    return count
                for x,y in dir:
                    new_i,new_j = coor_i+x,coor_j+y
                    if (new_i,new_j) in visit or new_i >= ROWS or new_i < 0 or new_j >= COLS or new_j < 0 or grid[new_i][new_j] == 1:
                        continue
                    visit.add((new_i, new_j))
                    q.append((new_i, new_j))
            
        return -1
