from collections import Counter
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        di=[(0,1),(0,-1),(1,0),(-1,0)]
        
        row=len(board)
        col=len(board[0])
        def dfs(i,j,ind):
            if ind==len(word)-1:
                return True
            for x,y in di:
                dx=x+i
                dy=y+j
                if 0<=dx<row and 0<=dy<col and (dx,dy) not in vi  and board[dx][dy]==word[ind+1]:
                    vi.add((dx,dy))
                    if dfs(dx,dy,ind+1):
                        return True
                    vi.remove((dx,dy))
            return False
        for i in range(row):
            for j in range(col):
                if board[i][j]==word[0]:
                    vi={(i,j)}
                    if dfs(i,j,0):
                        return True
        return False
        