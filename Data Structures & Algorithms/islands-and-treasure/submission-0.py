from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        INF = 2**31 - 1
        q = deque()
        #find all the treasures first, and set them as our starting points
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
        #q now has our starting points
        #on each iteration we want:
        #to mark the distance from the starting index,
        #add the next valid steps to our q
        #they all travel the same distance, so we can use one global variable
        distance = 1
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr,dc in directions:
                    nr,nc = r+dr, c+dc
                    if (nr in range(rows) 
                        and nc in range(cols) 
                        and grid[nr][nc] == INF):
                        #valid next step
                        q.append((nr,nc))
                        grid[nr][nc] = distance
            distance += 1

