# binary search algorithm implementation
# [5, 9, 17, 23, 25, 45, 59, 63, 71, 89]
# find key = 59
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key: # target found, return the index
            return mid
        elif arr[mid] < key:
            low = mid + 1 # discard the left half of the array
        else:
            high = mid - 1 # discard the right half of the array

    return -1  # Key not found