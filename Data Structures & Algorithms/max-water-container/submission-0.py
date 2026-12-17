class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        I want to return the max of (right - left) * min(heights[left], heights[right])

        CHALLENGES:
        - how I select which walls to pick?
            sorting doesn't make sense, I need the indicies for area computation

            I could try two pointers starting at either side of the array
            
            while left < right
                compute the area
                record its value if > max
                incr the index of the smallest between heights[left] and heights[right]



        l
                                    r
        1	7	2	5	4	7	3	6

        0   1   2   3   4   5   6   7
        """
        left = 0
        right = len(heights) - 1
        result = 0
        while left < right:
            area = (right - left) * min(heights[left], heights[right])
            result = max(result, area)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return result
        