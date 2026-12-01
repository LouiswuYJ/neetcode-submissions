class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # for i in range(len(arr)):
        #     if arr[(i + 1):]:
        #         max_num = max(arr[(i + 1):])
        #     else:
        #         break

        #     arr[i] = max_num

        # arr[-1] = -1

        # return arr

        right_max = -1
        length = len(arr)
        ans = [0] * length
        for i in range(length - 1, -1, -1):
            ans[i] = right_max
            right_max = max(arr[i], right_max)

        
        return ans
