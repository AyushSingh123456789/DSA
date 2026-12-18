# nums = [2,2,4,6,6,7,8]
# n = len(nums)
# prevValue = float("-inf")
# i = 0
# duplicateValue = []
#
# while i < n:
#     if nums[i] != prevValue:
#         prevValue = nums[i]
#         i += 1
#     else:
#         duplicateValue.append(nums[i])
#         i += 1
# print(duplicateValue)

# nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
nums = [1, 1]


def removeDuplicates(nums):
    n = len(nums)
    i, j = 0, 1

    if n == 0:
        return 0
    if n == 1:
        return 1

    while i < j and j <= len(nums) - 1:
        if nums[i] == nums[j]:
            nums.pop(j)
        elif nums[i] != nums[j]:
            i += 1
            j += 1
    return len(nums)


print(removeDuplicates(nums))
# Time complexity: O(n), Space Complexity: O(1)
