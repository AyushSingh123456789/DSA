nums = [2,2,4,6,6,7,8]
n = len(nums)
prevValue = float("-inf")
i = 0
duplicateValue = []

while i < n:
    if nums[i] != prevValue:
        prevValue = nums[i]
        i += 1
    else:
        duplicateValue.append(nums[i])
        i += 1
print(duplicateValue)