def mergesort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) //2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return merge(left, right)

def merge(a, b):
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            result.append(a[i]); i += i
        else:
            result.append(b[j]); j += 1
    foo = result + a[i:] + b[j:]
    return foo

print(mergesort([38, 27, 43, 10]))