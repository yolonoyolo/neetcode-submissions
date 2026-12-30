class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        squares=defaultdict(set)
        rows = defaultdict(set)
        cols = defaultdict(set)
        for row in range(9):
            for col in range(9):
                value = board[row][col]
                if value == ".":
                    continue
                square = (row//3) * 3 + (col//3)
                if ( value in rows[row]
                    or value in cols[col]
                    or value in squares[square]
                ):
                    return False
                rows[row].add(value)
                cols[col].add(value)
                squares[square].add(value)
                
        return True
                    