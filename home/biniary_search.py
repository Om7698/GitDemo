def binary_search(arr, target):
    low,high =0, len(arr)-1
    while low<= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid
        elif arr[mid]< target:
            low = mid+1
        else:
            high = mid+1
    return -1
array = [10, 20, 30, 45, 48, 89, 16, 15, 43]
target_value = 23
index = binary_search(array, target_value)
if index !=1:
    print(f"Target{target_value} found at index {index}")
else:
    print(f"Target{target_value} not found at index ")