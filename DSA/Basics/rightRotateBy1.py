nums = [2, 3, 5, 1, 6, 7, 8]
# print(id(nums))  => Just a memory location check
n = len(nums)

# Method 1: Using List Slicing and keeping in-place(nums[:]):

# nums[:] = nums[-1:] + nums[0 : n - 1]
# print(nums)

# Method 2: Using a for loop and temp var:

temp = nums[n - 1]
for i in range(n - 2, -1, -1):
    nums[i + 1] = nums[i]
nums[0] = temp
print(nums)
# print(id(nums))  => Just a memory location check.

# Time complexity = O(n), Space Complexity = O(1)
