class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        # Step 1: Initialize count
        count = 0
        # Step 2: Traverse each number
        for num in nums:
            # Step 3: Check even number of digits
            if len(str(num)) % 2 == 0:
                count += 1
        return count
