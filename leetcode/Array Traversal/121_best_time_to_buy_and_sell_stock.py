class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Step 1: Initialize variables
        minimum = float("inf")
        profit = 0
        # Step 2: Traverse stock prices
        for price in prices:
            # Step 3: Update minimum buying price
            minimum = min(minimum, price)
            # Step 4: Calculate maximum profit
            profit = max(profit, price - minimum)
        return profit
