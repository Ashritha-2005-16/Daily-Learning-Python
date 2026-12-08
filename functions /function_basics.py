1. Maximum of Three Numbers
Real-world example: Finding the highest employee salary

def maximum(a, b, c):
    # Find the maximum value
    return max(a, b, c)

print(maximum(25000, 45000, 35000))

Output: 45000

-------------------------------------------------------

2. Even and Prime Number Checker
Real-world example: Checking even roll numbers and generating prime numbers

# Check whether a number is even
def is_even(n):
    return n % 2 == 0

# Check whether a number is prime
def is_prime(n):
    if n < 2:
        return False

    # Check divisibility
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

print(is_even(10))
print(is_prime(7))

Output:
True
True

-------------------------------------------------------

3. Function Returning Sum and Average
Real-world example: Calculating total and average student marks

def stats(a, b):

    # Calculate total and average
    total = a + b
    average = total / 2

    # Return multiple values
    return total, average

# Unpack the returned values
s, avg = stats(80, 90)

print(s, avg)

Output: 170 85.0

-------------------------------------------------------

4. Greeting with Default Argument
Real-world example: Website welcome messages

# Define a function with a default argument
def greet(name="Guest"):
    return "Welcome " + name

# Call with and without an argument
print(greet())
print(greet("Ashritha"))

Output:
Welcome Guest
Welcome Ashritha

-------------------------------------------------------

5. Calculator Using Functions
Real-world example: Interactive calculator application

# Addition
def add(a, b):
    return a + b

# Subtraction
def subtract(a, b):
    return a - b

# Multiplication
def multiply(a, b):
    return a * b

# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Get input from the user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

# Perform the selected operation
if op == "+":
    print(add(a, b))
elif op == "-":
    print(subtract(a, b))
elif op == "*":
    print(multiply(a, b))
elif op == "/":
    print(divide(a, b))
else:
    print("Invalid operator")

Input: 10, 20, +
Output: 30.0

-------------------------------------------------------

6. Password Strength Checker
Real-world example: Basic password validation in registration forms

def check_password(password):

    # Check length, digit and uppercase letter
    if (len(password) >= 8
        and any(ch.isdigit() for ch in password)
        and any(ch.isupper() for ch in password)):
        return "Strong"

    return "Weak"

print(check_password("Python123"))
print(check_password("abc"))

Output:
Strong
Weak

Note: This is a basic password validation exercise.

-------------------------------------------------------

7. Temperature Converter with Unit Argument
Real-world example: Weather application

def convert(temp, unit):

    # Convert Celsius to Fahrenheit
    if unit == "C":
        return (temp * 9 / 5) + 32

    # Convert Fahrenheit to Celsius
    elif unit == "F":
        return (temp - 32) * 5 / 9

    return "Invalid unit"

print(convert(37, "C"))
print(convert(98.6, "F"))

Output:
98.6
37.0

-------------------------------------------------------

8. List All Prime Numbers Using is_prime()
Real-world example: Prime number generation

# Define a function to check prime numbers
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

# Define a function to list prime numbers
def list_primes(start, end):

    # Traverse the given range
    for num in range(start, end + 1):

        # Reuse the is_prime function
        if is_prime(num):
            print(num, end=" ")

    print()

list_primes(1, 20)

Output: 2 3 5 7 11 13 17 19

-------------------------------------------------------

9. Higher-Order Function
Real-world example: Image brightness adjustment

def increase_brightness(value):

    # Limit brightness to 255
    return min(value + 10, 255)

# Accept another function as an argument
def apply_n_times(func, value, n):

    # Apply the function n times
    for i in range(n):
        value = func(value)

    return value

print(apply_n_times(increase_brightness, 100, 3))

Execution: 100 -> 110 -> 120 -> 130
Output: 130

-------------------------------------------------------

10. Mutable Default Argument - Wishlist Management
Real-world example: E-commerce shopping wishlists

# Use None as the default argument
def item(product, cart=None):

    # Create a new list if not provided
    if cart is None:
        cart = []

    # Add the product
    cart.append(product)

    return cart

# Create separate wishlists
shoes = item("Shoes wishlist")
phones = item("Phones wishlist")
dress = item("Styling wishlist")

# Add a product to an existing wishlist
item("Bottom wear", dress)

# Display the wishlists
print(shoes)
print(phones)
print(dress)

Output:
['Shoes wishlist']
['Phones wishlist']
['Styling wishlist', 'Bottom wear']
