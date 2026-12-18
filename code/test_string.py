from brute_force import brute_force_search
from horspool import horspool_search

text = "ABCABCABC"
pattern = "ABC"

print("Brute Force")
positions, comparisons = brute_force_search(text, pattern)
print("Positions:", positions)
print("Comparisons:", comparisons)

print("\nHorspool")
positions, comparisons = horspool_search(text, pattern)
print("Positions:", positions)
print("Comparisons:", comparisons)