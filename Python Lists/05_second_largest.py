# Find the second largest distinct element in one traversal

def second_largest(nums):
    # Step 1: Initialize the two largest values.
    largest = second = None

    # Step 2: Traverse and update distinct largest values.
    for num in nums:
        if largest is None or num > largest:
            second = largest
            largest = num
        elif num < largest and (second is None or num > second):
            second = num

    # Step 3: Return None if no second distinct value exists.
    return second


if __name__ == "__main__":
    print(second_largest([4, 7, 2, 7, 6]))  # 6
