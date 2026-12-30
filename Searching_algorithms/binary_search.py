def binary_search(arr, key):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid +1
        else:
            high = mid-1
    return -1

n = int(input("Enter the size of array: "))
arr = []
for i in range(n):
    element = int(input(f"Enter {i} th element: "))
    arr.append(element)
target = int(input("Enter a number to find in the array: "))

print("Sorted Array: ",sorted(arr))
index = binary_search(sorted(arr),target)
if index != -1:
    print("Found the element at index:",index)
else:
    print("Element is not in the array")

