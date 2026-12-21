def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(i+1,n):
            if arr[i] > arr[j]:
                arr[i],arr[j] = arr[j], arr[i]
    return arr
arr = [8,2,4,3,9,10]
sorted_array = bubble_sort(arr)
print(sorted_array)
