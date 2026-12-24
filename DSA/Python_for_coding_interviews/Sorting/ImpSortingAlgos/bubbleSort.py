# The Optimized Version of Bubble Sort:

# Concept: Compare adjacent elements and swap them if they are in the wrong order.

arr  = [5,3,8,4,6]
n = len(arr)
for i in range(n):
    sorted = False
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1] :
            arr[j], arr[j+1] = arr[j+1], arr[j]
            sorted = True
    if sorted == False:
        break
print(arr)

# Best: O(n) with an optimized version.

# Average: O(n²).

# Worst: O(n²).

# Space: O(1).