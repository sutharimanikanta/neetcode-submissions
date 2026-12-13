class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res=[]
        def chec(row,col):
            for i in range(row):
                if col == queen[i]:
                    return False
                elif abs(row-i)==abs(col-queen[i]):
                    return False
            return True
        b=[["."]*n for _ in range(n)]
        def sol(r,queen):
            if r==n:
                res.append(["".join(s) for s in b])
                return 
            for i in range(n):
                if chec(r,i):
                    queen[r]=i
                    b[r][i]="Q"
                    sol(r+1,queen)
                    b[r][i]="."
                    queen[r]=-1
        queen=[-1]*n
        sol(0,queen)
        return res



        