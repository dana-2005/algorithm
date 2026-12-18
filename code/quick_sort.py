def quick_sort(arr):
    comparisons = 0

    if len(arr) <= 1:
        return arr, comparisons

    pivot = arr[len(arr) // 2]

    left = []
    middle = []
    right = []

    for x in arr:
        comparisons += 1

        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            middle.append(x)

    left_sorted, left_comp = quick_sort(left)
    right_sorted, right_comp = quick_sort(right)

    comparisons += left_comp + right_comp

    return left_sorted + middle + right_sorted, comparisons