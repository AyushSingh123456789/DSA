# Concept: Find the smallest element and place it at the beginning. Repeat for the remaining elements.

arr = [5,4,1,2,3,6]
n = len(arr)
for i in range(n):
    minIdx = i
    for j in range(i+1, n):
        if arr[j] < arr[minIdx]:
            minIdx = j
    arr[i], arr[minIdx] = arr[minIdx], arr[i]
print(arr) 

# Best: O(n²).

# Average: O(n²).

# Worst: O(n²).

# Space: O(1).

# Use: When minimizing the number of swaps is useful.