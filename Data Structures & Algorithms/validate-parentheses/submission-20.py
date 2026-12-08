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
            elif stack and char == key[stack[-1]]:
                    stack.pop()
            else:
                return False 

        return not stack  