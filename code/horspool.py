def build_shift_table(pattern):

    m = len(pattern)
    table = {}

    for i in range(m - 1):
        table[pattern[i]] = m - 1 - i

    return table


def horspool_search(text, pattern):

    n = len(text)
    m = len(pattern)

    table = build_shift_table(pattern)

    comparisons = 0
    positions = []

    i = m - 1

    while i < n:

        k = 0

        while k < m:

            comparisons += 1

            if pattern[m - 1 - k] != text[i - k]:
                break

            k += 1

        if k == m:
            positions.append(i - m + 1)

        shift_char = text[i]

        i += table.get(shift_char, m)

    return positions, comparisons