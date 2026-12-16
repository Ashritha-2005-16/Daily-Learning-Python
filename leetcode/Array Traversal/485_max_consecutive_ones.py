class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # Step 1: Initialize counters
        count = 0
        maximum = 0
        # Step 2: Traverse the array
        for num in nums:
            # Step 3: Count consecutive ones
            if num == 1:
                count += 1
                maximum = max(maximum, count)
            # Step 4: Reset count when zero appears
            else:
                count = 0
        return maximum
