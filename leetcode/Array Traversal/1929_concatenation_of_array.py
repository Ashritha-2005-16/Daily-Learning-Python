# LeetCode 1929 - Concatenation of Array
# Reference solution | Time: O(n) | Space: O(n) for the output

class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        # Append the array to itself.
        return nums + nums
