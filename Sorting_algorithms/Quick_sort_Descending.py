swaps = 0
partitions = 0

def partition(arr, low, high):
    global swaps, partitions
    pivot = arr[low]
    i = low
    j = high
    partitions += 1
    while i<j:
        while arr[i] >= pivot and i <=high-1:
            i += 1
        while arr[j] <= pivot and j >= low +1:
            j -= 1
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
            swaps += 1
    arr[low],arr[j] = arr[j], arr[low]
    return j




def Quick_sort(arr, low, high):
    if low < high:
        mid = partition(arr, low, high)
        Quick_sort(arr, low, mid-1)
        Quick_sort(arr, mid+1, high)

arr = [34,3,56,32,2,1,5]
Quick_sort(arr, 0, len(arr)-1)
print(arr)
print("Top 3 element: ")
for element in range(3):
    print(arr[element])
print("Total swaps:",swaps)
print("total Partition:",partitions)
