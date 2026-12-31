class Solution:
    """
    quick approach breakdown pausing the timer here caues i'd be talking it through fairly quickly, we iterterate the grid if we see a letter that matches our first letter we can start a dfs search to see it it extends into our word legally and if we do have a result we can end early if we make it to the end we can assume false. some considerations for space and time at best its o(n) if not letter matches the firstone but then we're doing dfs on every legal move thatyields in a closer substring to our answer though we are going to be lookig at an early exit but lets assume a grid thatALMOST has the word on almost every iteration we could essentially be calling dfs on every letter or most all with no answer, and we cannot mark a grid visited in this case due to the chance of a letter being a part of the word for a future sequence. 
    space we can have up to len(word) for the size of our call stack and uhh yea thats all
    """
    
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        def dfs(r,c,i):
            if i == len(word)-1:
                return True
 
            temp = board[r][c]
            board[r][c] = "#"

            #check every next possible direction
            for dr,dc in directions:
                nr,nc = r+dr, c+ dc
                if (
                    0 <= nr < rows
                    and 0 <= nc <cols
                    and board[nr][nc] == word[i+1]
                ):
                    if dfs(nr,nc,i+1):
                        board[r][c] = temp
                        return True
            board[r][c] = temp
                
            return


        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r,c,0):
                        return True

        return False