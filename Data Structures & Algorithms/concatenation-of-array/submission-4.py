class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # ans = nums * 2
        # return ans
        ans = []
        for i in range(len(nums) * 2):
            if i <= len(nums) - 1:
                ans.append(nums[i])
            else:
                ans.append(nums[i - (len(nums))])
        return ans



        