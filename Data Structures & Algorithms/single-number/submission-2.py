class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # h = {}

        # for num in nums:
        #     if num in h:
        #         h.pop(num, None)
        #     else:
        #         h[num] = 1

        # return next(iter(h))

        res = 0
        for num in nums:
            res = num ^ res
        return res
        