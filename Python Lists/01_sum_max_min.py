# Sum, maximum and minimum without built-in aggregation functions

def sum_max_min(nums):
    if not nums:
        raise ValueError("List must not be empty")

    # Step 1: Initialize values.
    total = 0
    largest = smallest = nums[0]

    # Step 2: Traverse and update each value.
    for num in nums:
        total += num
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num

    # Step 3: Return the results.
    return total, largest, smallest


if __name__ == "__main__":
    print(sum_max_min([3, 1, 4, 2]))  # (10, 4, 1)
