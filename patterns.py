# Day 02 - Python Patterns

# 10 Pattern Programs Using Nested Loops

n = 5

# 1. Right-angled Triangle
print("\n1. Right-angled Triangle")

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()


# 2. Inverted Triangle
print("\n2. Inverted Triangle")

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# 3. Right-aligned Triangle
print("\n3. Right-aligned Triangle")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")
    for j in range(i):
        print("*", end=" ")
    print()


# 4. Square Pattern
print("\n4. Square Pattern")

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()


# 5. Pyramid Pattern
print("\n5. Pyramid Pattern")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(i):
        print("*", end=" ")
    print()


# 6. Diamond Pattern
print("\n6. Diamond Pattern")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(i):
        print("*", end=" ")
    print()


# 7. Increasing Number Pattern
print("\n7. Increasing Number Pattern")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 8. Repeated Number Pattern
print("\n8. Repeated Number Pattern")

for i in range(1, n + 1):
    for j in range(i):
        print(i, end=" ")
    print()


# 9. Decreasing Number Pattern
print("\n9. Decreasing Number Pattern")

for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# 10. Floyd's Triangle
print("\n10. Floyd's Triangle")

num = 1

for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()


# End of Day 02 - Python Patterns
