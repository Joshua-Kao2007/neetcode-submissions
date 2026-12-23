class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        count = 0
        dir = [(-1,0), (1,0), (0,1), (0,-1)]
        visit = set()

        for i in range(ROWS):
            for j in range(COLS):
                if (i,j) in visit:
                    continue
                visit.add((i,j))
                if grid[i][j] != "1":
                    continue
                count += 1
                q = deque([(i,j)])
                while q:
                    coor_i,coor_j = q.popleft()
                    grid[coor_i][coor_j] = "0"
                    for x,y in dir:
                        if 0 <= coor_i+x<ROWS and 0 <=coor_j+y<COLS and (coor_i+x, coor_j+y) not in visit and grid[coor_i+x][coor_j+y] == "1":
                            visit.add((coor_i+x,coor_j+y))
                            q.append((coor_i+x,coor_j+y))

        return count   