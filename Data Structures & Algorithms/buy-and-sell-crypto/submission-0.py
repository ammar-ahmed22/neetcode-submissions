class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # sell always after buy
        # if profit is negative, move buy -> sell and increment sell
        # otherwise move sell

        max_p = 0
        buy, sell = 0, 1
        while sell < len(prices):
            profit = prices[sell] - prices[buy]
            max_p = max(max_p, profit)
            if profit < 0:
                buy = sell
            sell += 1
        return max_p
            