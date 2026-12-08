class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_num = 0
        for i in range(len(prices)):
            for p in prices[(i+1):]:
                if p - prices[i] > max_num:
                    max_num = p - prices[i]
                
        return max_num

