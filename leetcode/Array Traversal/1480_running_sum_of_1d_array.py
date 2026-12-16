# LeetCode 1480 - Running Sum of 1d Array
# Reference solution | Time: O(n) | Extra space: O(1)

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        # Add the previous prefix sum to each element.
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        return nums
