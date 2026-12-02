class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        di=[(1,0),(-1,0),(0,1),(0,-1)]
        h=len(heights)
        w=len(heights[0])
        def dfs(r,c,vi):
            vi.add((r,c))
            for dr,dc in di:
                nr=dr+r
                nc=dc+c
                if 0<=nr<h and 0<=nc<w and heights[nr][nc]>=heights[r][c] and (nr,nc) not in vi:
                    dfs(nr,nc,vi)
        p=set()
        a=set()
        res=[]
        for i in range(w):
            dfs(0,i,p)
            dfs(h-1,i,a)
        for i in range(h):
            dfs(i,0,p)
            dfs(i,w-1,a)
        for i in range(h):
            for j in range(w):
                if (i,j) in p and (i,j) in a:
                    res.append([i,j])
        return res
