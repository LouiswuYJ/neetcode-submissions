class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = list(s)
        t_list = list(t)

        hash_s = {}
        hash_t = {}

        for c in s_list:
            if c in hash_s:
                hash_s[c] += 1
            else:
                hash_s[c] = 1

        for c in t_list:
            if c in hash_t:
                hash_t[c] += 1
            else:
                hash_t[c] = 1

        return hash_s == hash_t