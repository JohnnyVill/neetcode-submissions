class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        buckets = [[] for _ in range(len(nums) + 1)]
        for n in nums:
           freq[n] = freq.get(n,0) + 1
        for key, val in freq.items():
            buckets[val].append(key)
        res = []
        for i in range(len(buckets) - 1, -1 ,-1):
            if len(res) == k:
                return res
            if buckets[i]:
                res.extend(buckets[i])


