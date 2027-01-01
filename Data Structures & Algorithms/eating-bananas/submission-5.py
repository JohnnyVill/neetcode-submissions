class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minRate = 1
        maxRate = max(piles)
        
        minSpeed = maxRate

        while minRate <= maxRate:
            m = minRate + (maxRate - minRate) // 2
            timeSpent = 0
            for i in piles:
                timeSpent += math.ceil(i/m)
            if timeSpent <= h:
                minSpeed = min(minSpeed, m)
                maxRate = m - 1
            elif timeSpent > h:
                minRate = m + 1

        return minSpeed
            
