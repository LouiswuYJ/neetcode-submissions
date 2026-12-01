class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            if arr[(i + 1):]:
                max_num = max(arr[(i + 1):])
            else:
                break

            arr[i] = max_num

        arr[-1] = -1

        return arr
