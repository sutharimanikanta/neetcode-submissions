class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        candidates.sort()
        def sol(s,p,t):
            if t==target:
                res.append(p.copy())
                return 
            for i in range(s,len(candidates)):
                if t+candidates[i]<=target:
                    if i>s and candidates[i]==candidates[i-1]:
                        continue 
                    p.append(candidates[i])
                    sol(i+1,p,t+candidates[i])
                    p.pop()
        sol(0,[],0)
        return res
            