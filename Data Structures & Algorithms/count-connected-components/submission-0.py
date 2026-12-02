class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        p=list(range(n))
        rank=[0]*n
        def find(x):
            if x!=p[x]:
                p[x]=find(p[x])
            return p[x]
        def union(x,y):
            px=find(x)
            py=find(y)
            if px==py:
                return False
            else:
                if rank[px]>rank[py]:
                    p[py]=px
                elif rank[py]>rank[px]:
                    p[px]=py
                else:
                    rank[px]+=1
                    p[py]=px
            return True
        for u,v in edges:
            union(u,v)
        s=set()
        for i in range(n):
            s.add(find(i))
        return len(s)


        
            



        