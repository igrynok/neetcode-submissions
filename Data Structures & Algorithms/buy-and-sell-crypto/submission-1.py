class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left, right = 0, 0 
        profit_max = 0

        while right + 1 < len(prices):
            right += 1
            if prices[right] <= prices[left]:
                left = right
                continue
            else:
                profit_max = max(profit_max, prices[right] - prices[left])

        return profit_max



        