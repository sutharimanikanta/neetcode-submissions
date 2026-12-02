from collections import defaultdict
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        dic=defaultdict(list)
        s=[]
        n=len(temperatures)
        mon=[-1]*n
        res=[]
        for i in range(n):
            dic[temperatures[i]].append(i)
            while s and temperatures[s[-1]]<temperatures[i]:
                mon[s[-1]]=temperatures[i]
                s.pop()
            s.append(i)
        for st,e in enumerate(mon):
            if e==-1:
                res.append(0)
            for k in dic[e]:
                if k>st:
                    res.append(k-st)
                    break
        return res