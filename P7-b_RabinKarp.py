
def rabin_karp(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0:
        return list(range(n + 1))

    if m > n:
        return []

    d = 256
    q = 101
    p = 0
    t = 0
    h = pow(d, m - 1, q)

    positions = []

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):
        if p == t:
            if text[i:i + m] == pattern:
                positions.append(i)

        if i < n - m:
            t = (d * (t - ord(text[i]) * h)
                 + ord(text[i + m])) % q

    return positions


text = "ABABDABACDABABCABAB"
pattern = "ABABCABAB"

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.:26PG030204")

print("Rabin-Karp:", rabin_karp(text, pattern))
