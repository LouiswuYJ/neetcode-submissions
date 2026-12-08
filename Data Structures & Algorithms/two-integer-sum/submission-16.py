class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for i in range(len(nums)):
            if nums[i] in hash_map: # 4
                return [nums.index(hash_map[nums[i]]), i]
            else: # not in hash
                hash_map[target - nums[i]] = nums[i] # 7 - 3 = 4 => {4 => 3}