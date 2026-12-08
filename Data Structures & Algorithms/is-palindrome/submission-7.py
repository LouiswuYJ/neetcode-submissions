class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = []
        for c in s:
            if c.isalnum():
                chars.append(c.lower())

        left = 0
        right = len(chars) - 1

        while left < right:
            if chars[left] == chars[right]:
                left += 1
                right -= 1
            else:
                return False

        return True


        # chars[0] == chars[18]
        # chars[1] == chars[17]
        # chars[2] == chars[16]
        # ...
        # chars[left] chars[right ]

        # n o l e m o n n o m e l o n