class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        # Step 1: Initialize maximum wealth
        richest = 0
        # Step 2: Calculate each customer's wealth
        for customer in accounts:
            wealth = sum(customer)
            # Step 3: Update maximum wealth
            richest = max(richest, wealth)
        # Step 4: Return maximum wealth
        return richest
