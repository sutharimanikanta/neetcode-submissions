class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        def sol(s,p,t):
            if t==target:
                res.append(p.copy())
                return 
            for i in range(s,len(nums)):
                if nums[i]+t> target:
                    continue
                p.append(nums[i])
                sol(i,p,t+nums[i])
                p.pop()
        sol(0,[],0)
        return res
        