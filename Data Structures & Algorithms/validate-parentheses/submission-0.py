class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hash = {
            '(': ')',
            '{': '}',
            '[': ']'
        }
        for c in s:
            if c in hash:
                stack.append(c)
            else:
                if not stack:
                    return False
                if c != hash[stack.pop()]:
                    return False
        
        return not stack

        