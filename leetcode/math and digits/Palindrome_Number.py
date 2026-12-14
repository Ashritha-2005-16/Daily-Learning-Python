class Solution:
    def isPalindrome(self, x: int) -> bool:

        # Step 1: Handle negative numbers
        if x < 0:
            return False

        # Step 2: Store original number
        original = x
        reverse = 0

        # Step 3: Reverse the number
        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x //= 10

        # Step 4: Compare both numbers
        return original == reverse

# Time Complexity: O(log n)
# Space Complexity: O(1)
