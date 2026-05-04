# counting_sort.py
# Counting Sort - simple linear time sorting
arr = [4, 2, 2, 8, 3, 3, 1]
print("Original array:", arr)

# Find the maximum element to know the range of the count array
max_val = arr[0]
for num in arr:
    if num > max_val:
        max_val = num

count = [0] * (max_val + 1)
for num in arr:
    count[num] += 1

# Change count[i] so that count[i] contains the position of this number in output
for i in range(1, len(count)):
    count[i] += count[i - 1]

output = [0] * len(arr)
for num in reversed(arr):
    output[count[num] - 1] = num
    count[num] -= 1

print("Sorted array:  ", output)
