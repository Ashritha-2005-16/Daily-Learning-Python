class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # Step 1: Initialize variables
        total = 0
        res = []
        # Step 2: Calculate running sum
        for num in nums:
            total += num
            res.append(total)
        # Step 3: Return result
        return res
