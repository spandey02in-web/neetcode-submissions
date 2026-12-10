
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n):

            while stack and heights[stack[-1]] >= heights[i]:

                height = heights[stack.pop()]

                left = stack[-1] if stack else -1

                width = i - left - 1

                area = height * width

                max_area = max(max_area, area)

            stack.append(i)

        # Process remaining bars
        while stack:

            height = heights[stack.pop()]

            left = stack[-1] if stack else -1

            width = n - left - 1

            area = height * width

            max_area = max(max_area, area)

        return max_area
