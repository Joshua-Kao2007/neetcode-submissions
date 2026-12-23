class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        if not image:
            return
        
        ROWS,COLS = len(image), len(image[0])
        if sr < 0 or sr >= ROWS or sc < 0 or sc >= COLS or image[sr][sc] == color:
            return image
        
        i,j=sr,sc
        original_color = image[i][j]
        queue = deque([(i,j)])
        visit = set()
        visit.add((i,j))
        dir = [(-1,0), (1,0), (0,-1), (0,1)]
        while queue:
            for _ in range(len(queue)):
                coor_i, coor_j = queue.popleft()
                image[coor_i][coor_j] = color
                for x,y in dir:
                    if 0 <= coor_i+x < ROWS and 0 <= coor_j+y < COLS and image[coor_i+x][coor_j+y] == original_color:
                        queue.append((coor_i+x, coor_j+y))
                        visit.add((coor_i+x, coor_j+y))
        return image