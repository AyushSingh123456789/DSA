nums = [1,2,3,3,4,5,5]
n = len(nums)
smallestNum = float("-inf")
sortedCheck = False
for i in range(n):
    if nums[i] >= smallestNum:
        smallestNum = nums[i]
        sortedCheck = True
    else:
        sortedCheck = False
        break
print(sortedCheck)