class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        v=set()
        ro=len(grid)
        co=len(grid[0])
        def sol(i,j):
            di=[(0,-1),(0,1),(-1,0),(1,0)]
            d=deque([(i,j)])
            v.add((i,j))
            p=1
            while d:
                r,c=d.popleft()
                
                for dr,dc in di:
                    nc=dc+c
                    nr=dr+r
                    if (0<=nc<co and 0<=nr<ro and grid[nr][nc]==1 and
                    (nr,nc) not in v) :
                        v.add((nr,nc))
                        d.append((nr,nc))
                        p+=1
            return p
        ma=0
        for i in range(ro):
            for j in range(co):
                if grid[i][j] ==1 and (i,j) not in v:
                    
                    #print(h)
                    ma=max(ma,sol(i,j))
        return ma
        