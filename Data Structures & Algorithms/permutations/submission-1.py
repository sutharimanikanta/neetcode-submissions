class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        u=[False]*len(nums)
        n=len(nums)
        def sol(p):
            if len(p)==n:
                res.append(p.copy())
                return 
            for i in range(n):
                if u[i]:
                    continue 
                p.append(nums[i])
                u[i]=True
                sol(p)
                p.pop()
                u[i]=False  
        sol([])
        return res


        