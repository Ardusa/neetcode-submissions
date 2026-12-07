class Solution:
    def maxArea(self, heights: List[int]) -> int:
        leftPtr, rightPtr = 0, len(heights) - 1
        maxWater = 0

        while leftPtr < rightPtr:
            left, right = heights[leftPtr], heights[rightPtr]
            curr = min(left, right) * (rightPtr - leftPtr)

            if curr > maxWater:
                maxWater = curr
            
            if left < right:
                leftPtr += 1
            else:
                rightPtr -= 1
        
        return maxWater