class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r=len(board)
        c=len(board[0])
        rows=[set() for _ in range(r)]
        cols=[set() for _ in range(c)]
        square=[set() for _ in range(r)]
        for i in range(r):
            for j in range(c):
                s=(i//3)*3+(j//3)
                if board[i][j] !=".":
                    if board[i][j] in rows[i] or board[i][j] in cols[j] or board[i][j] in square[s]:
                        print(i,j)
                        return False
                    else:
                        rows[i].add(board[i][j]) 
                        cols[j].add(board[i][j]) 
                        square[s].add(board[i][j]) 
        return True
