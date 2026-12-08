class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = {
            "}": "{",
            "]": "[",
            ")": "("
        }
        arr = []

        for c in s:
            if c not in hash_map:
                arr.append(c)
            else:
                if not arr or arr[-1] != hash_map[c]:
                    return False
                arr.pop()
            
        return not arr