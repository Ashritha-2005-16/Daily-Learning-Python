class Solution:
    def secondLargest(self, nums: list[int]):
        # Step 1: Initialize largest values
        largest = float("-inf")
        second = float("-inf")
        # Step 2: Traverse the array
        for num in nums:
            # Step 3: Update largest and second largest
            if num > largest:
                second = largest
                largest = num
            elif largest > num > second:
                second = num
        # Step 4: Check if second largest exists
        if second == float("-inf"):
            return None
        return second
