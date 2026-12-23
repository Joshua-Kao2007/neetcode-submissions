class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        max_count = 0
        dir = [(-1,0), (1,0), (0,1), (0,-1)]
        visit = set()

        for i in range(ROWS):
            for j in range(COLS):
                if (i,j) in visit:
                    continue
                visit.add((i,j))
                cur_count = 0
                q = deque([(i,j)])

                while q:
                    coor_i,coor_j = q.popleft()
                    if grid[coor_i][coor_j] != 1:
                        continue
                    cur_count += 1
                    for x,y in dir:
                        if 0 <= coor_i+x<ROWS and 0 <=coor_j+y<COLS and (coor_i+x, coor_j+y) not in visit:
                            visit.add((coor_i+x,coor_j+y))
                            q.append((coor_i+x,coor_j+y))

                max_count = max(max_count, cur_count)
        return max_count   