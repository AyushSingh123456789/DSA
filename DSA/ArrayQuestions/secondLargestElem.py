nums = [55, 32, 97, -55, 45, 32, 88, 91]
n = len(nums)
max1 = float("-inf")
max2 = float("-inf")


# Approach1: Brute Force Approach => Use the built-in .sort() method, and print the second last element.
# Time Complexity: O(n) and Space Complexity: O(1)


# Optimal Solution:


def secondLargest(nums, max1, max2):
    for i in range(n):
        if nums[i] > max1 and nums[i] > max2:
            max2 = max1
            max1 = nums[i]
        elif nums[i] < max1 and nums[i] > max2:
            max2 = nums[i]
    return max2


print(secondLargest(nums, max1, max2))

# Time Complextiy: O(n)
# Space Complexity: O(1)
