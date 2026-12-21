def partition(arr, low, high):
    pivot = arr[low]
    i = low
    j = high
    while i < j:
        while arr[i] <= pivot and i <= high-1:
            i += 1
        while arr[j] >= pivot and j >= low+1:
            j -= 1
        if i < j:
            arr[i],arr[j] = arr[j],arr[i] # To swapp the elements
    # to swapp the pivot
    arr[low],arr[j] = arr[j],arr[low]
    return j # because it is the sorted element in the array

def quick_sort(arr, low, high):
    if low < high:
        mid = partition(arr, low, high)
        quick_sort(arr, low, mid-1)
        quick_sort(arr, mid+1, high)
    
    
    

arr = [4, 1, 7, 5, 6, 3, 8]
n = len(arr)
quick_sort(arr, 0, n-1)
print(arr)
