class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        max height is the min of the two bars
        width is the distance of the two bars positions
        max amounnt of water would be height * width
        Approach:
        max counter 
        two pointers record the min of the two bars
        move pointer of the least heigh up repeat
        return max counter 
        '''
        l = 0
        r = len(heights) - 1
        max_area = 0

        while l < r:
            capacity = min(heights[l], heights[r])
            area = (r - l) * capacity
            max_area = max(max_area, area)
            if heights[l] == capacity:
                l += 1
            else:
                r -= 1
        return max_area