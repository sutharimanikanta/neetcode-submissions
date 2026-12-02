class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        def sol(start,pat):
            if start==len(s):
                res.append(pat.copy())
                return 
            for end in range(start,len(s)):
                if palin(start,end):
                    pat.append(s[start:end+1])
                    sol(end+1,pat)
                    pat.pop()
        def palin(start,end):
            k=s[start:end+1]
            return k==k[::-1]
        sol(0,[])
        return res
        
                
            
           
        