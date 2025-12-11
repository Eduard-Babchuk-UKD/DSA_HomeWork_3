def bubble_sort(array):
    for i in range(len(array)):
        swapped = False 
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
        if not swapped:
            break
    
    print("Відсортований масив:", array)

bubble_sort([27, 482, 93, 16, 564, 8, 105, 21, 356, 891])