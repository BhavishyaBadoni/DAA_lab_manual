# heap_sort.py
# Heap Sort - simple non-linear time sorting using a max heap
arr = [12, 11, 13, 5, 6, 7]
print("Original array:", arr)

# Heapify subtree rooted at index i
def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

n = len(arr)
# Build max heap
for i in range(n // 2 - 1, -1, -1):
    heapify(arr, n, i)

# Extract elements from heap one by one
for i in range(n - 1, 0, -1):
    arr[0], arr[i] = arr[i], arr[0]
    heapify(arr, i, 0)

print("Sorted array:  ", arr)
