class Solution:
    def maxArea(self, heights: List[int]) -> int:

        area = 0
        maxArea = 0
        left = 0
        right = len(heights) -1

        while left < right:
            if heights[left] < heights[right]:

                area = min(heights[left], heights[right]) * (right- left)
                left+=1
                
            
            elif heights[right] <= heights[left]:
                area = min(heights[left], heights[right]) * (right- left)
                right-=1
                

            maxArea = max(maxArea, area)
        return maxArea
        