# Count occurrences of a target element

def count_occurrences(nums, target):
    # Step 1: Initialize the counter.
    count = 0

    # Step 2: Check each element.
    for num in nums:
        if num == target:
            count += 1

    # Step 3: Return the count.
    return count


if __name__ == "__main__":
    print(count_occurrences([1, 2, 2, 3, 2], 2))  # 3
