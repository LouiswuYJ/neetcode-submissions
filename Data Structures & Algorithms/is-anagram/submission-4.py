class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = list(s)
        t_list = list(t)

        s_hash = {}
        t_hash = {}

        for c in s_list:
            if c in s_hash:
                s_hash[c] += 1
            else:
                s_hash[c] = 1

        for c in t_list:
            if c in t_hash:
                t_hash[c] += 1
            else:
                t_hash[c] = 1

        return s_hash == t_hash