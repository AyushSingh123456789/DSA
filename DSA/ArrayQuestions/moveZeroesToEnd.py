# Don't change the place of the non-zero elements.
nums = [1, 0, 0, 0, 2, 4, 3, 0, 0, 3, 5, 1]
n = len(nums)
# Brute Force Solution:

# for i in nums:
#     if i == 0:
#         nums.remove(i)
#         nums.append(i)
# print(nums)


# Optimal solution:(NO SORTING: cause that with reverse=True, will disrupt the positions of non-zero elements)

i = 0
while i < n:
    if nums[i] == 0:
        for j in range(i + 1, n):
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                break
    i += 1
print(nums)
