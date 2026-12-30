def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
n = int(input("Enter the size of array: "))
arr = []
for i in range(n):
    element = int(input(f"Enter {i} th element: "))
    arr.append(element)
target = int(input("Enter a number to find in the array: "))

print("Array: ",arr)
index = linear_search(sorted(arr),target)
if index != -1:
    print("Found the element at index:",index)
else:
    print("Element is not in the array")