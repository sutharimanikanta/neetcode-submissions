class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        n=len(s)
        def palin(p):
            return p==p[::-1]
        def sol(i,temp):
            if i==n:
                res.append(temp.copy())
                return  
            for j in range(i+1,n+1):
                sub=s[i:j]
                if palin(sub):
                    temp.append(sub)
                    sol(j,temp)
                    temp.pop()
        sol(0,[])
        return res
        