class Solution:
    def trap(self, height: List[int]) -> int:

        if not height:
            return 0

        max_left = []
        max_right = []

        prev = 0 
        for item in height:
            prev = max(item, prev)
            max_left.append(prev)

        prev = 0
        for item in reversed(height):
            prev = max(item, prev)
            max_right.append(prev)
        max_right.reverse()

        return sum(
            min(max_left[i], max_right[i]) - height[i]
            for i in range(len(height))
        )

        





        