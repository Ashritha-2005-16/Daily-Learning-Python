# LeetCode 66 - Plus One
# Reference solution | Time: O(n) | Extra space: O(1) excluding output

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Traverse from the last digit to propagate any carry.
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        # All digits were 9, so a new leading digit is required.
        return [1] + digits
