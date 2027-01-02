class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack: list[int] = []
        max_area= 0
        n = len(heights)
        for i in range(n + 1):
            curr_height = heights[i] if i < n else 0
            while stack and heights[stack[-1]]>curr_height:
                top_idx = stack.pop()
                height = heights[top_idx]
                width = i if not stack else i - stack [-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
        return max_area