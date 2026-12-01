class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {
            ")": "(",
            "}": "{",
            "]": "["
        }
        stack = []
        for char in s:
            if char not in hash_map:
                stack.append(char)
            else:
                if not stack or stack[-1] != hash_map[char]:
                    return False
                stack.pop()
        return not stack