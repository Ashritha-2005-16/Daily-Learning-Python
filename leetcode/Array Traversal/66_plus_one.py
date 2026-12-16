class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        # Step 1: Traverse from right to left
        for i in range(len(digits) - 1, -1, -1):
            # Step 2: Add one if digit is less than 9
            if digits[i] < 9:
                digits[i] += 1
                return digits
            # Step 3: Handle carry
            digits[i] = 0
        # Step 4: Handle all digits being 9
        return [1] + digits
