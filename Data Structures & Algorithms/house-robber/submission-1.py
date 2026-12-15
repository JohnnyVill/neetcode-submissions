class Solution:
    def rob(self, nums: List[int]) -> int:
        curRob = 0
        prevRob = 0
        for i in nums:
            temp = prevRob
            curRob = max(curRob + i, prevRob)
            prevRob = curRob
            curRob = temp
        return prevRob
            
