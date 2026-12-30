class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # for ts you just gotta find the greatest
        # difference in buying and selling
        left=  0
        right = 1
        max_profit = 0
        while right < len(prices):
            buy = prices[left]
            sell = prices[right]
            profit = sell - buy
            max_profit = max(profit, max_profit)
            if profit < 0:
                left = right
            else:
                right += 1
        return max_profit