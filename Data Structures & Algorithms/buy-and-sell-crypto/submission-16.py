class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max_num = 0
        # for i in range(len(prices)):
        #     for p in prices[(i+1):]:
        #         if p - prices[i] > max_num:
        #             max_num = p - prices[i]
                
        # return max_num

        profit = 0
        left, right = 0, 1

        while right < len(prices):
            if prices[right] > prices[left]:
                diff = prices[right] - prices[left]
                profit = max(profit, diff)
            else:
                left = right
            
            right += 1
        
        return profit


