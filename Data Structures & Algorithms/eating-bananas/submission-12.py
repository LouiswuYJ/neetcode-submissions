class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left <= right:
            mid = (left + right) // 2
            result = 0

            for num in piles:
                result += math.ceil(float(num) / mid)

            if result <= h:
                result = mid
                right = mid - 1
            else:
                left = mid + 1
        
        return left