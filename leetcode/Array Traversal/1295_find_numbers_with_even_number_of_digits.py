# LeetCode 1295 - Find Numbers with Even Number of Digits
# Reference solution | Time: O(n * d) | Extra space: O(d)
# d is the maximum number of digits.

class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for num in nums:
            # Check whether the digit count is even.
            if len(str(num)) % 2 == 0:
                count += 1
        return count
