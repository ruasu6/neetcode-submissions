class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        j = 0
        k = len(heights)-1
        while j < k:
            height = min(heights[j], heights[k])
            width = k - j
            tmp = height * width
            area = max(area, tmp)
            if heights[j] < heights[k]:
                j += 1
            elif heights[k] < heights[j]:
                k -= 1
            elif heights[j] == heights[k]:
                j += 1
                k -= 1
        return area


        