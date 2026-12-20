import random

def partition(A, p, r):
    x = A[r]  # CLRS 1
    i = p - 1  # CLRS 2
    for j in range(p, r):  # CLRS 3
        if A[j] <= x:  # CLRS 4
            i += 1  # CLRS 5
            A[i], A[j] = A[j], A[i]  # CLRS 6
    A[i+1], A[r] = A[r], A[i+1]  # CLRS 7
    return i + 1  # CLRS 8


def randomized_partition(A, p, r):
    i = random.randint(p, r)  # CLRS 1
    A[i], A[r] = A[r], A[i]  # CLRS 2
    return partition(A, p, r)  # CLRS 3


def randomized_select(A, p, r, i):
    if p == r:  # CLRS 1
        return A[p]  # CLRS 2
    q = randomized_partition(A, p, r)  # CLRS 3
    k = q - p + 1  # CLRS 4
    if i == k:  # CLRS 5
        return A[q]  # CLRS 6
    if i < k:  # CLRS 7
        return randomized_select(A, p, q-1, i)  # CLRS 8
    return randomized_select(A, q+1, r, i-k)  # CLRS 9

random.seed(216)
for n in range(1, 51):
    A = [random.randrange(25) for _ in range(n)]
    for i in range(1, n+1):
        assert randomized_select(A[:], 0, n-1, i) == sorted(A)[i-1]
print("1275 selection tests passed")
