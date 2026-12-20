# CLRS 32.1: NAIVE-STRING-MATCHER. CLRS T[j] is T[j - 1] here (0-indexed strings).
def naive_string_matcher(T, P):
    n, m = len(T), len(P)
    shifts = []
    for s in range(n - m + 1):            # line 1: for s = 0 to n - m
        if P == T[s:s + m]:               # line 2: P[1:m] == T[s+1:s+m]
            shifts.append(s)              # line 3: "Pattern occurs with shift" s
    return shifts

def comparisons(T, P):
    """Spell out the implicit loop of line 2, which stops at the first mismatch."""
    n, m = len(T), len(P)
    per_shift = []
    for s in range(n - m + 1):
        j = 0                             # characters matched so far
        while j < m and P[j] == T[s + j]:
            j += 1
        per_shift.append(j if j == m else j + 1)   # + 1 for the mismatch
    return per_shift

for T, P in [("acaabc", "aab"),                  # Figure 32.3
             ("000010001010001", "0001")]:       # Exercise 32.1-1
    c = comparisons(T, P)
    print(f"T = {T}, P = {P}")
    print("  valid shifts:", naive_string_matcher(T, P))
    print("  comparisons per shift:", c, "total", sum(c))

# Worst case: T = a^n, P = a^m, every shift is valid and costs m comparisons
print(" n   m  comparisons  (n-m+1)m")
for n in (8, 16, 32, 64):
    m = n // 2
    total = sum(comparisons("a" * n, "a" * m))
    assert total == (n - m + 1) * m
    assert naive_string_matcher("a" * n, "a" * m) == list(range(n - m + 1))
    print(f"{n:2} {m:3} {total:12} {(n - m + 1) * m:9}")
