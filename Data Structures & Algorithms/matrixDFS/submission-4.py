class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid), len(grid[0])
        visit = set()
        def helper(i: int, j: int, visit):
            if (i >= ROWS or i < 0 or j >= COLS or j < 0) or ((i,j) in visit) or (grid[i][j] == 1):
                return 0
            if i == ROWS-1 and j == COLS-1:
                return 1
            visit.add((i,j))
            count = helper(i+1,j,visit) + helper(i-1,j,visit) + helper(i,j+1,visit) + helper(i,j-1,visit)
            visit.remove((i,j))
            return count
        return helper(0,0, visit)