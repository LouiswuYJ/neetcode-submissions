class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # num = int("".join(str(x) for x in digits))
        # num += 1

        # arr = [str(num)]

        # result = [int(num) for num in arr[0]]
        
        # return result

        if not digits:
            return [1]

        if digits[-1] < 9:
            digits[-1] += 1
            return digits
        else:
            return self.plusOne(digits[:-1]) + [0]
