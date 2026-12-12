num = [13, 15, 16, 18, 20]
n = len(num)

# Method1:

# smallestNum = float("-inf")
# sortedFlag = False
#
# for i in range(n):
#     if num[i] >= smallestNum:
#         smallestNum = num[i]
#         sortedFlag = True
#     else:
#         sortedFlag = False
#         break
# print(sortedFlag)

# Optimized Method:


def checkSorted():
    for i in range(n - 1):
        if num[i] > num[i + 1]:
            return False
    return True


print(checkSorted())
