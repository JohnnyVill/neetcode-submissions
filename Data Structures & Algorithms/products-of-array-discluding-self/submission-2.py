class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        [1,6,24,48]
        [1,1,2,8]
        prefix = [1]
        postfix = [1]
        pre = 1
        post = 1
        for i in range(len(nums)-1):
            n = pre * nums[i]
            prefix.append(n)
            pre = n
        for i in range(len(nums)-1, 0, -1):
            n = post * nums[i]
            postfix.append(n)
            post = n

        pre_length = len(prefix) - 1
        post_length = len(postfix) - 1
        for i in range(post_length, -1, -1):
            prefix[pre_length - i] = postfix[i] * prefix[pre_length - i]
            
        return prefix
            
