class Solution(object):
    def backtrack(self,row,cols,diags,antidiags,boards,n,game):
        if row==n:
            # //add current game to boards
            board=["".join(r) for r in game]
            boards.append(board)
            return 
        for col in range(n):
            if col in cols:
             #queen cannot sit there
             continue
            
            diag=col-row

            if diag in diags:
                continue
            
            antidiag=col+row

            if antidiag in antidiags:
                continue
            
            cols.add(col)
            diags.add(diag)
            antidiags.add(antidiag)

            game[row][col]="Q"

            self.backtrack(row+1,cols,diags,antidiags,boards,n,game)

            cols.remove(col)
            diags.remove(diag)
            antidiags.remove(antidiag)

            game[row][col] = "."



    def solveNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        boards=[]
        cols=set()
        diags=set()
        antidiags=set()

        game = [['.' for _ in range(n)] for _ in range(n)]

        self.backtrack(0,cols,diags,antidiags,boards,n,game)
        return boards
        # return game
        