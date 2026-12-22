class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights) - 1
        best = 0

        while left < right:
            currentHeight = min(heights[left], heights[right])
            currentWidth = right - left
            currentArea = currentHeight * currentWidth
            best = max(best, currentArea)

            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1

        return best



        