class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # if target not in nums:
        #     return -1

        # for i in range(len(nums)):
        #     if nums[i] == target:
        #         return i
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid
            elif target > nums[mid]:
                left = mid + 1
            else:
                right = mid - 1
        
        return -1
