import random

def counting_sort(A, k, key=lambda x: x):
    B = [None] * len(A)  # CLRS 1
    C = [0] * (k+1)  # CLRS 2–3
    for x in A:  # CLRS 4
        C[key(x)] += 1  # CLRS 5
    for i in range(1, k+1):  # CLRS 7
        C[i] += C[i-1]  # CLRS 8
    for x in reversed(A):  # CLRS 11
        v = key(x)  # CLRS 11
        B[C[v]-1] = x  # CLRS 12
        C[v] -= 1  # CLRS 13
    return B  # CLRS 14

A = [2, 5, 3, 0, 2, 3, 0, 3]
print(counting_sort(A, 5))

records = [(2, "a"), (1, "b"), (2, "c"), (1, "d")]
by_key = lambda x: x[0]
print(counting_sort(records, 2, by_key))
random.seed(214)
for n in range(100):
    records = [(random.randrange(10), j) for j in range(n)]
    assert counting_sort(records, 9, by_key) == sorted(
        records, key=by_key)
print("100 stable counting-sort tests passed")
