# Remove even numbers safely (without modifying the input during traversal)

def remove_even_numbers(nums):
    # Step 1: Create a result list.
    result = []

    # Step 2: Keep only odd numbers.
    for num in nums:
        if num % 2 != 0:
            result.append(num)

    # Step 3: Return the filtered list.
    return result


if __name__ == "__main__":
    print(remove_even_numbers([1, 2, 3, 4, 5]))  # [1, 3, 5]
