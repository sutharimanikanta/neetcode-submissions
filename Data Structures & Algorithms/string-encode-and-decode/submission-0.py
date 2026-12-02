class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for n in strs:
            s+=str(len(n))+"#"+n
        return s
    def decode(self, s: str) -> List[str]:
        i=0
        res=[]
        while i <len(s):
            j=i
            while s[j]!="#":
                j+=1
            v=int(s[i:j])
            i=j+1
            res.append(s[i:i+v])
            i+=v
        return res


