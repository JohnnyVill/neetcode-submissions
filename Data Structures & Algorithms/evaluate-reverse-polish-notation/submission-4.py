class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i in "+-*/":
                first = int(stack.pop())
                second = int(stack.pop())
                res = 0
                if i == '-':
                    res = second - first
                elif i == '+':
                    res = first + second
                elif i == '*':
                    res = first * second
                elif i == '/':
                    res = int(second/first)
                stack.append(res)
            else:
                stack.append(int(i))
        return stack[0]
        