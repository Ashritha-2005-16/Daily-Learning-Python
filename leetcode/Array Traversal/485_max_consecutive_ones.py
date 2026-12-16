# LeetCode 485 - Max Consecutive Ones
# Reference solution | Time: O(n) | Extra space: O(1)

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        max_count = 0
        for num in nums:
            # Count consecutive ones; reset when a zero appears.
            if num == 1:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 0
        return max_count
