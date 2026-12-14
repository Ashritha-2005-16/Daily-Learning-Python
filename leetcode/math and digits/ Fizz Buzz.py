# Problem: Fizz Buzz
# LeetCode: 412
# Topic: Loops and Conditional Statements
# Language: Python

# Real-World Application: E-commerce Promotional System
# An e-commerce company provides special offers to customers
# based on their order numbers.
# Every 3rd order  -> Discount
# Every 5th order  -> Free Delivery
# Every 15th order -> Discount + Free Delivery
# Other orders     -> Standard Service

# Example:
# Order 1  -> Standard Service
# Order 3  -> Discount
# Order 5  -> Free Delivery
# Order 15 -> Discount + Free Delivery

# The FizzBuzz algorithm demonstrates how multiple business
# conditions can be checked in the correct order.

# Python code:

class Solution:
    def fizzBuzz(self, n: int) -> list[str]:

        # Step 1: Create an empty list to store results
        result = []

        # Step 2: Traverse numbers from 1 to n
        for i in range(1, n + 1):

            # Step 3: Check divisibility by both 3 and 5
            if i % 3 == 0 and i % 5 == 0:
                result.append("FizzBuzz")

            # Step 4: Check divisibility by 3
            elif i % 3 == 0:
                result.append("Fizz")

            # Step 5: Check divisibility by 5
            elif i % 5 == 0:
                result.append("Buzz")

            # Step 6: Convert the number into a string
            else:
                result.append(str(i))

        # Step 7: Return the final result
        return result


# Driver Code
if __name__ == "__main__":

    # Get input from the user
    n = int(input("Enter a number: "))

    # Create an object
    obj = Solution()

    # Call the method and display the result
    print(obj.fizzBuzz(n))


# Sample Input:
# 15

# Sample Output:
# ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8",
#  "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]



