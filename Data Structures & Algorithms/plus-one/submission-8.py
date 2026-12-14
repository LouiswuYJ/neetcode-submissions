class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num = int("".join(str(x) for x in digits))
        num += 1

        arr = [str(num)]

        result = [int(num) for num in arr[0]]
        
        return result