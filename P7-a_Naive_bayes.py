
def naive_search(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    positions = []

    for i in range(n - m + 1):
        j = 0

        while j < m and text[i + j] == pattern[j]:
            j += 1

        if j == m:
            positions.append(i)

    return positions


text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.:26PG030204")

print("Naive Matching:", naive_search(text, pattern))
