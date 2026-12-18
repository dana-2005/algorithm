def brute_force_search(text, pattern):

    comparisons = 0
    positions = []

    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):

        match = True

        for j in range(m):

            comparisons += 1

            if text[i + j] != pattern[j]:
                match = False
                break

        if match:
            positions.append(i)

    return positions, comparisons