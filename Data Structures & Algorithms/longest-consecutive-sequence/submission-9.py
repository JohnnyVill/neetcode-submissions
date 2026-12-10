class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq = set(nums)
        longest = 0

        for n in seq:
            if n + 1 not in seq:
                curr = n
                curr_seq = 1
                while curr - 1 in seq:
                    curr_seq += 1
                    curr -= 1
                longest = max(longest, curr_seq)
        return longest