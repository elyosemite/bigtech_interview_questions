def selection_sort(arr):
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

def selection_sort2(arr):
    arr_length = len(arr)

    for i in range(arr_length - 1):
        main_index = i
        
        for j in range(i + 1, arr_length):
            if arr[j] < arr[main_index]:
                main_index = j
        arr[i], arr[main_index] = arr[main_index], arr[i]

def print_array(arr):
    for val in arr:
        print(val, end=" ")
    print()

if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11, 8, 2, 1, 0]
    
    print("Original array: ", end="")
    print_array(arr)
    
    selection_sort2(arr)
    
    print("Sorted array: ", end="")
    print_array(arr)
