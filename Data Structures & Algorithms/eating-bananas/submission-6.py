class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            mid = (left + right) // 2
            result = 0

            for num in piles:
                result += (num + mid - 1) // mid

            if result <= h:
                right = mid
            else:
                left = mid + 1
        
        return left