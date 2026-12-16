# quick sort implementation 

def partition(arr, low, high):
    pivot = arr[low]  # First element as pivot
    i = low + 1
    j = high

    while i <= j:
        # Move i forward
        while i <= high and arr[i] <= pivot:
            i += 1

        # Move j backward
        while j >= low and arr[j] > pivot:
            j -= 1

        # Swap elements
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]

    # Place pivot at correct position
    arr[low], arr[j] = arr[j], arr[low]

    return j

def quick_sort(arr, low, high):

    if low < high:
        p=partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

# Main program
arr = [10, 7, 8, 9, 1, 5]

print("Original Array:", arr)

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)

