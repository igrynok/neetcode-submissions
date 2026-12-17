class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 1 
        profit_max = 0

        while right < len(prices):
            if prices[right] <= prices[left]:
                left = right
            else:
                profit_max = max(profit_max, prices[right] - prices[left])
            right += 1

        return profit_max



        