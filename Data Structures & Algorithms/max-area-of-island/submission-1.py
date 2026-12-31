class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #process -> iterate the cells if we find an island dfs and remove its trace
        rows = len(grid)
        cols = len(grid[0])
        ans = 0
        directions = [(0,1),
                (0,-1),
                (1,0),
                (-1,0)]
        def dfs(row,col):
            #return the size of the island.
            #travel right left down and up
            if grid[row][col] == 0:
                return 0
            grid[row][col] = 0
            size = 0
            
            for dr,dc in directions:
                nr,nc = row+ dr, col+dc
                if nr in range(0,rows) and nc in range(0,cols):
                    size += dfs(nr,nc)
            return 1 + size


        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    ans = max(ans, dfs(row,col))

        return ans