class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        self.solve(nums,[],res)
        return res
    def solve(self,lis: List[int],p: List[int],res: List[int])-> List[List[int]]:
        if len(lis)==0:
            res.append(p.copy())
            return 
        x=lis[0]
        p.append(x)
        self.solve(lis[1:],p,res)
        p.pop()
        self.solve(lis[1:],p,res)
