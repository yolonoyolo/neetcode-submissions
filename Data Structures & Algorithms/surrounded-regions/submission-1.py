class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #basically walk through and remove a region if any n does't touch an edge
        #start at the edge, use the grid to mark the safe O's as S afe, then on your second pass within the boundries go for the kills
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        rows = len(board)
        cols = len(board[0])
        def dfs(r,c,mark):
            board[r][c] = mark
            for dr,dc in directions:
                nr,nc = r+dr, c+dc
                if (nr in range(0,rows) 
                    and nc in range(0,cols) 
                    and board[nr][nc] == "O"):
                    #valid neighbour dfs further
                    dfs(nr,nc,mark)

        #iterate the edges first mark S
        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows-1 or c == 0 or c==cols-1:
                    if board[r][c] == "O":
                        dfs(r,c,"S")
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "S":
                    board[r][c] = "O"
                elif board[r][c] == "O":
                    dfs(r,c,"X")

        
                    

