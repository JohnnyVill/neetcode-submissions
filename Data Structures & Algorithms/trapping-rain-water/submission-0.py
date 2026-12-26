class Solution:
    def trap(self, height: List[int]) -> int:
        '''
        keep track of all trapped water.
        keep the biggest colum in the l and r counter
        '''
        l = 0
        r = len(height) - 1
        cur_l = height[l]
        cur_r = height[r]
        total = 0

        while l < r:
            if cur_l <= cur_r:
                l += 1
                cur_l = max(cur_l, height[l])
                total += cur_l - height[l]
            else:
                r -= 1
                cur_r = max(cur_r, height[r])
                total += cur_r - height[r]
        return total