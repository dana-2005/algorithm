from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort

numbers = [5, 2, 8, 1, 9]

sorted1, comp1 = insertion_sort(numbers.copy())
sorted2, comp2 = merge_sort(numbers.copy())
sorted3, comp3 = quick_sort(numbers.copy())

print("Insertion Sort")
print(sorted1)
print("Comparisons:", comp1)

print("\nMerge Sort")
print(sorted2)
print("Comparisons:", comp2)

print("\nQuick Sort")
print(sorted3)
print("Comparisons:", comp3)