# CLRS 16.1: INCREMENT on a k-bit counter A[0 : k-1], A[0] = lowest bit.
def increment(A):
    """Add 1 modulo 2**k; return the number of bits flipped."""
    k = len(A)
    i = 0                            # line 1
    while i < k and A[i] == 1:       # line 2
        A[i] = 0                     # line 3
        i += 1                       # line 4
    if i < k:                        # line 5
        A[i] = 1                     # line 6
        return i + 1
    return i                         # i == k: all k bits were reset

def bits(A):                         # print A[k-1] ... A[0], like Figure 16.2
    return "".join(map(str, reversed(A)))

# Figure 16.2: 8-bit counter from 0 to 16, running total cost
A = [0] * 8
total = 0
print(" value  A[7..0]   total")
print(f"{0:6}  {bits(A)}  {total:6}")
for n in range(1, 17):
    total += increment(A)
    print(f"{n:6}  {bits(A)}  {total:6}")
    assert total == 2 * n - n.bit_count() < 2 * n

# bit A[i] flips floor(n / 2^i) times
n = 16
print([n // 2**i for i in range(8)], "sum =", sum(n // 2**i for i in range(8)))

# Overflow: 11111111 + 1 resets all k bits and line 6 is skipped
A = [1] * 8
print(bits(A), "->", end=" ")
c = increment(A)
print(bits(A), "flips", c)
