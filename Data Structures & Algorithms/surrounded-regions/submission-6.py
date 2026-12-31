class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #basically walk through and remove a region if any n does't touch an edge
        #start at the edges, use the grid to mark the safe O's as S afe, then on your second pass within the boundries go for the kills
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        rows = len(board)
        cols = len(board[0])
        def dfs(r,c):
            board[r][c] = "S"
            for dr,dc in directions:
                nr,nc = r+dr, c+dc
                if (
                    nr in range(0,rows) 
                    and nc in range(0,cols) 
                    and board[nr][nc] == "O"
                    ):
                    #valid neighbour dfs further
                    dfs(nr,nc)

        #iterate the edges first mark S
        for r in range(rows):
            if board[r][cols-1] == "O":
                dfs(r,cols-1)
            if board[r][0] == "O":
                dfs(r,0)
        for c in range(cols):
            if board[rows-1][c] == "O":
                dfs(rows-1,c)
            if board[0][c] == "O":
                dfs(0,c)

        #kill the stragglers and restore the safe's
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "S":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    board[r][c] = "X"

        
                    

