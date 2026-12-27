class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights)-1
        max = 0
        for i in range(0, len(heights)):
            if  (r-l)*min(heights[l], heights[r])> max:
                max = (r-l)*min(heights[l], heights[r])
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return max