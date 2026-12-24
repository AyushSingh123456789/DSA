# Method 1: Brute Force Solution

nums = [2, 3, 1, 5, 6, 7]
n = len(nums)
k = 3

k1 = k % n  # total rotations
# this ejects out the unecessary rotations in case of values which are multiples of n, e.g. if n = 6 and k = 8 => k1 = 8 % 6 = 2 => 2 rotations only.
# e.g. if n = 6, k = 12 => 12 % 6 = 0 => 0 Rotations.
# k1 always results in b/w 0 to n-1.

# for _ in range(total_rotations):
#     e = nums.pop()
#     nums.insert(0, e)
# print(nums)

# Time complexity: O(k1 * n)
# Space complexity: O(1)

# Method2: Better Solution(List Slicing)

# nums[:] = nums[n - k :] + nums[: n - k]
# print(nums)

# Time complexity: O(n)
# Space complexity: O(1)


# Method3: Optimal Solution


def reverse(left, right):
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


reverse(n - k1, n - 1)  # Reverse last k1 elements
reverse(0, n - k1 - 1)  # Reverse the remaining elements
reverse(0, n - 1)  # Reverse the whole list
print(nums)
