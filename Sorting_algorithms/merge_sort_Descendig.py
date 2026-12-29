comparisons = 0
mergers = 0
recursive_calls= 0

def merge_array(left, right):
    result = []
    global comparisons, mergers 
    i,j = 0, 0
    n,m = len(left), len(right)
    mergers += 1 # Updates when merge operations is called
    while i < n and j < m:
        comparisons += 1 # updates when an element is compared with another element
        if left[i] >= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i < n:
        result.append(left[i])
        i += 1
    while j < m:
        result.append(right[j])
        j += 1
    return result
def merge_sort(arr):
    global recursive_calls
    recursive_calls += 1 # Count the total recursion occured during the sorting
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left_arr = arr[:mid]
    right_arr = arr[mid:]
    left = merge_sort(left_arr)
    right = merge_sort(right_arr)
    return merge_array(left, right)

arr = [25,6,11,2,78,32,12,1,2]
sorted_arr = merge_sort(arr)
print(sorted_arr)
print("Total Recursions: ", recursive_calls)
print("Total Merge occured:", mergers)
print("Total Comparisions occured:", comparisons)
