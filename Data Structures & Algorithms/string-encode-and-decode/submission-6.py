class Solution:

    def encode(self, strs: List[str]) -> str:
        coded = ""
        for word in strs:
            count = len(word)
            delimiter = f"{str(count)}#"
            coded += delimiter + word
        return coded


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        length = len(s)
        while i < length:
            num = i
            while s[i].isdigit():
                i += 1
            end = s[num:i]
            start = i + 1
            word = s[start:int(end) + start]
            res.append(word)
            i = int(end) + start
        print(res)
        return res

