def binary_search(arr, target):
    low = 0
    high = len(arr) -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid +1
        else:
            high = mid -1
    return -1
n = int(input("Enter the size of array: "))
arr = []
for i in range(n):
    element = int(input(f"Enter {i} th element: "))
    arr.append(element)
target = int(input("Enter a number to find in the array: "))

print("Sorted Array: ",sorted(arr))
print("Found the element at index:",binary_search(sorted(arr),target))

