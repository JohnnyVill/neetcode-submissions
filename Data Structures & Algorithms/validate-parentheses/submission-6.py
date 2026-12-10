class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_map = {
            '[': ']',
            '{': '}',
            '(': ')'
        }

        for c in s:
            if c in valid_map:
                stack.append(c)
            elif stack:
                peek = stack[-1]
                if valid_map[peek] != c:
                    return False
                stack.pop()
            else:
                return False
        if not stack:
            return True
        return False
