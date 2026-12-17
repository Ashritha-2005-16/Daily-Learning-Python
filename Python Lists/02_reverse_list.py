# Reverse a list in place using two pointers

def reverse_list(nums):
    # Step 1: Initialize the two pointers.
    left, right = 0, len(nums) - 1

    # Step 2: Swap elements and move toward the middle.
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    # Step 3: Return the modified list.
    return nums


if __name__ == "__main__":
    print(reverse_list([1, 2, 3, 4]))  # [4, 3, 2, 1]
