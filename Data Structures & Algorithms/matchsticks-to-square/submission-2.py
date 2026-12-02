
class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        t=sum(matchsticks)
        if t%4!=0:
            return False
        tar=t//4

        s=[0]*4
        matchsticks.sort(reverse=True)
        def sol(i):
            if i==len(matchsticks):
                return True
            for k in range(4):
                if s[k]+matchsticks[i]<=tar:
                    s[k]+=matchsticks[i]
                    if sol(i+1):
                        return True
                    s[k]-=matchsticks[i]
            return False
        return sol(0)





        