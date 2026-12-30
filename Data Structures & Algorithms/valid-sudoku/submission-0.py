class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        #want to check every row column and grid that a number belongs to.
        #can hash the rows and columns to check duplicates
        for row in board:
            rvals = set()
            for value in row:
                if value not in rvals:
                    rvals.add(value)
                elif value != ".":
                    return False
                
        col = 0
        while col < cols:
            cvals = set()
            for i in range(rows):
                value = board[i][col]
                if value not in cvals:
                    cvals.add(value)
                elif value != ".":
                    return False
            col+=1

        # (row / 3) * 3 + (col / 3) gives us the square that any number index 
        # we can map that square to a set so 1rst figure out which square a number belongs to then map 
        #thatsquare to its set
        squares = {}
        for row in range(rows):
            for col in range(cols):
                square = (row//3) * 3 + (col//3)
                if square not in squares:
                    squares[square] = set(board[row][col])
                elif board[row][col] not in squares[square]:
                    squares[square].add(board[row][col])
                elif board[row][col] != ".":
                    return False
        return True
                    