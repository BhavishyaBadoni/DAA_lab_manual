# radix_sort.py
# Radix Sort - simple linear time sorting for integers
arr = [170, 45, 75, 90, 802, 24, 2, 66]
print("Original array:", arr)

# Counting sort for each digit position
def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1

    for i in range(n):
        arr[i] = output[i]

# Find the maximum number to know number of digits
max_val = arr[0]
for num in arr:
    if num > max_val:
        max_val = num

exp = 1
while max_val // exp > 0:
    counting_sort_for_radix(arr, exp)
    exp *= 10

print("Sorted array:  ", arr)
