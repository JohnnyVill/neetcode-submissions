class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        while l <= r:
            m = l + (r - l) // 2
            if nums[l] <= nums[r]:
                print(nums[m],nums[l],nums[r])
                return nums[l]
            if nums[l] > nums[r] and nums[m] > nums[r]:
                l = m + 1
                m = l + (r - l) // 2
            elif nums[l] > nums[r] and nums[m] < nums[r]:
                r = m + 1
                m = l + (r - l) // 2
            
            if nums[l] > nums[r] and nums[l] > nums[m]:
                l = l + 1
