class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        ma=float('-inf')
        while l<r:
            a=(r-l)*(min(heights[l],heights[r]))
            ma=max(ma,a)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return ma

        