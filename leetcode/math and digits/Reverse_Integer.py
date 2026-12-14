class Solution:
    def reverse(self, x: int) -> int:

        # Step 1: Identify the sign
        sign = -1 if x < 0 else 1

        # Step 2: Convert to positive number
        x = abs(x)
        reverse = 0

        # Step 3: Reverse the digits
        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10

        # Step 4: Restore the sign
        reverse *= sign

        # Step 5: Check 32-bit integer range
        if reverse < -2**31 or reverse > 2**31 - 1:
            return 0

        return reverse

# Time Complexity: O(log n)
# Space Complexity: O(1)
