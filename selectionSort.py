def selection_sort(arr):
    n = len(arr)
    for i in range(n-1):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

    print("Відсортований масив:", arr)

selection_sort([27, 482, 93, 16, 564, 8, 105, 21, 356, 891])