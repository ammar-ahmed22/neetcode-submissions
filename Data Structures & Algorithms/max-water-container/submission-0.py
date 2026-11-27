class Solution:
    def maxArea(self, heights: List[int]) -> int:
        def calcArea(l: int, r: int) -> int:
            length = r - l
            height = min(heights[l], heights[r])
            return length * height

        max_area = 0
        l, r = 0, len(heights) - 1
        while l < r:
            max_area = max(max_area, calcArea(l, r))
            if heights[l] > heights[r]:
                r -= 1
            elif heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
                l += 1
        return max_area
