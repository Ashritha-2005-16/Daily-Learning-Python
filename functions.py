#1 factorial.py

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result


num = int(input("Enter a number: "))
print("Factorial:", factorial(num))

#2 prime.py

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
num = int(input("Enter a number: "))
if is_prime(num):
    print("Prime number")
else:
    print("Not a prime number")
  

#3 palindrome.py

def is_palindrome(text):
    return text == text[::-1]


word = input("Enter a word: ")

if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")

