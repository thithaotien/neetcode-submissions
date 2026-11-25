class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {')': '(', '}' : '{', ']': '['}
        for c in s:
            if c in d:
                if not stack or stack[-1] != d[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return True if len(stack) == 0 else False