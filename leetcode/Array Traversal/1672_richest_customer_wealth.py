# LeetCode 1672 - Richest Customer Wealth
# Reference solution | Time: O(m*n) | Extra space: O(1)

class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest = 0
        for customer in accounts:
            # Sum the balances for each customer.
            wealth = sum(customer)
            richest = max(richest, wealth)
        return richest
