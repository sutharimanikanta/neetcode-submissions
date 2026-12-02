from collections import defaultdict
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits =="":
            return []
        h=defaultdict(list)
        h={
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }
        
        res=[]
        def back(s,p):
            if len(p)==len(digits):
                res.append("".join(p[:]))
                return 
            for j in range(s,len(digits)):
                for ne in h[digits[j]]:
                    p.append(ne)
                    back(j+1,p)
                    p.pop()
            return res
        return back(0,[])




        