class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        fl=[1]*n
        ll=[1]*n
        
        for i in range(1,n):
            fl[i]=fl[i-1]*nums[i-1]
            ll[n-i-1]=ll[n-i]*nums[n-i]
        res=[x*y for x,y in zip(fl,ll)]
        return res 

        