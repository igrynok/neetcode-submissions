class Solution:
    def maxArea(self, heights: List[int]) -> int:

        max_water = 0
        left, right = 0, len(heights) - 1

        while left < right:
            max_water = max(max_water, min(heights[right], heights[left])*(right - left))
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_water
        