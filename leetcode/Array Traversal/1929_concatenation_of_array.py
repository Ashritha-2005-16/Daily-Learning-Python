class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # Step 1: Initialize result
        res = []
        # Step 2: Traverse the array twice
        for _ in range(2):
            for num in nums:
                res.append(num)
        # Step 3: Return result
        return res
