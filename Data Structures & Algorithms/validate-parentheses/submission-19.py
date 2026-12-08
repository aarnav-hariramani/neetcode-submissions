class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        key = {
            '(': ')',
            '{': '}',
            '[': ']'
        }

        for char in s:
            
            if char in key:
                stack.append(char)
            else:
                if stack and char == key[stack[-1]]:
                    stack.pop()
                else:
                    return False

        if not stack:
            return True
        else:
            return False    