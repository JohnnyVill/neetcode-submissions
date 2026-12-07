class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        ana = {}

        for word  in strs:
            freq = [0] * 26

            for c in word:
                pos = ord(c) - ord('a')
                freq[pos] += 1
        
            if tuple(freq) not in ana:
                ana[tuple(freq)] = []
            ana[tuple(freq)].append(word)
        
        for values in ana.values():
            res.append(values)
        
        return res

        