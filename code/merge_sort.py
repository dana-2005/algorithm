def merge_sort(arr):
    comparisons = 0

    if len(arr) <= 1:
        return arr, comparisons

    mid = len(arr) // 2

    left, left_comp = merge_sort(arr[:mid])
    right, right_comp = merge_sort(arr[mid:])

    comparisons += left_comp + right_comp

    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged, comparisons