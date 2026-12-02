class Solution:
    def trap(self, height: List[int]) -> int:
        import copy 
        n=len(height)
        ps=copy.deepcopy(height)
        ss=copy.deepcopy(height)
        res=0
        for i in range(1,n):
            ps[i]=max(ps[i],ps[i-1])
            t=n-i-1
            ss[t]=max(ss[t],ss[t+1])
        for i in range(n):
            res+=min(ps[i],ss[i])-height[i]
        return res 


