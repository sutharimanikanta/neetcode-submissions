class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        u=[False]*len(nums)
        def sol(p):
            if len(p)==len(nums):
                res.append(p[:])
                return 
            for k in range(len(nums)):
                if u[k]:
                    continue
                p.append(nums[k]) 
                u[k]=True
                sol(p)
                p.pop()
                u[k]=False
        sol([])
        return res

        