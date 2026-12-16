import string
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # h = {}
        
        # for s in strs:
        #     sorted_s = "".join(sorted(s))
        #     if sorted_s in h:
        #         h[sorted_s].append(s)
        #     else:
        #         h[sorted_s] = [s]

        # return list(h.values())

        res = {}

        for s in strs:
        # 1. 建立 {'a': 0, 'b': 0, ..., 'z': 0} 統計目前單字的字母
            count = {ch: 0 for ch in string.ascii_lowercase}
            for c in s:
                count[c] += 1

            # 2. 轉成不可變的 tuple 當作分組標籤
            key = tuple(count.values())

            # 3. 檢查標籤是否已經存在於 res 中（取代 defaultdict 的地方）
            if key not in res:
                res[key] = []  # 第一次遇到這種組合，先建立一個空陣列

            # 4. 把單字放進對應的分組裡
            res[key].append(s)

        return list(res.values())