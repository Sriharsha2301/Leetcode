class Solution(object):
    
    def backtrack(self,row,col,n,board,rows,cols,boxes):
        # if self.solved:
        #     return
        if row == n:
            self.solved = True
            return

        if board[row][col]!=".":
            if row==n-1 and col==n-1:
                # sudoko is 
                self.solved=True
            else:
                if col==n-1:
                    self.backtrack(row+1,0,n,board,rows,cols,boxes)
                else:
                    self.backtrack(row,col+1,n,board,rows,cols,boxes)
                return
        else:
            for d in range(1,n+1):
                if d in rows[row]:
                    continue
                if d in cols[col]:
                    continue

                idx=(row//3)*3+(col//3)
                if d in boxes[idx]:
                    continue

                rows[row].add(d)
                cols[col].add(d)
                boxes[idx].add(d)

                board[row][col]=str(d)

                if row==n-1 and col==n-1:
                    # sudoko is solved
                    self.solved=True
                else:
                    if col==n-1:
                        self.backtrack(row+1,0,n,board,rows,cols,boxes)
                    else:
                        self.backtrack(row,col+1,n,board,rows,cols,boxes)


                if not self.solved:
                    board[row][col]="."

                    rows[row].remove(d)
                    cols[col].remove(d)
                    boxes[idx].remove(d)



            

        
        

            
    def solveSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """

        self.solved=False
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]!=".":
                    dig=int(board[i][j])

                    idx=(i//3)*3+(j//3)

                    rows[i].add(dig)
                    cols[j].add(dig)
                    boxes[idx].add(dig)

                

        self.backtrack(0,0,9,board,rows,cols,boxes)
  

        