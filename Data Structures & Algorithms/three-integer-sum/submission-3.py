class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            num1 = nums[i]
            l = i + 1
            r = len(nums) - 1
            while l < r:
                # while nums[l] == num1:
                #     l += 1
                if num1 + nums[l] + nums[r] == 0:
                    if [num1, nums[l], nums[r]] not in res:
                        res.append([num1, nums[l], nums[r]])
                    r -= 1
                    l += 1
                elif num1 + nums[l] + nums[r] > 0:
                    r -= 1
                elif num1 + nums[l] + nums[r] < 0:
                    l += 1
        return res
