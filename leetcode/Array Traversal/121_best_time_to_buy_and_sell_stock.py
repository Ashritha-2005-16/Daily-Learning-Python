# LeetCode 121 - Best Time to Buy and Sell Stock
# Reference solution | Time: O(n) | Extra space: O(1)

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            # Track the lowest price seen so far.
            min_price = min(min_price, price)
            # Calculate and update the best possible profit.
            max_profit = max(max_profit, price - min_price)
        return max_profit
