class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        ma=0
        for i in nums:
            m=1
            if i-1 in nums:
                continue
            else:
                while i+1 in nums:
                    m+=1
                    i=i+1
            ma=max(m,ma)
        return ma
                
            

        