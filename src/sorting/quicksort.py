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

def quicksort(A, p, r):
    if p < r:  # CLRS 1
        q = partition(A, p, r)  # CLRS 3
        quicksort(A, p, q-1)  # CLRS 4
        quicksort(A, q+1, r)  # CLRS 5

def randomized_partition(A, p, r):
    i = random.randint(p, r)  # CLRS 1
    A[i], A[r] = A[r], A[i]  # CLRS 2
    return partition(A, p, r)  # CLRS 3

def randomized_quicksort(A, p, r):
    if p < r:  # CLRS 1
        q = randomized_partition(A, p, r)  # CLRS 2
        randomized_quicksort(A, p, q-1)  # CLRS 3
        randomized_quicksort(A, q+1, r)  # CLRS 4

def comparison_count(A, p, r, randomized):
    if p >= r:
        return 0
    if randomized:
        q = randomized_partition(A, p, r)
    else:
        q = partition(A, p, r)
    return (r-p + comparison_count(A, p, q-1, randomized)
            + comparison_count(A, q+1, r, randomized))

# Deliberate bad pivot choice: sorted input, fixed last pivot.
from math import log
random.seed(212)
print(" n    fixed    random avg    2n ln n")
for n in (32, 64, 128, 256, 512):
    fixed = comparison_count(list(range(n)), 0, n-1, False)
    assert fixed == n*(n-1)//2
    avg = sum(comparison_count(list(range(n)), 0, n-1, True)
              for _ in range(100)) / 100
    print(f"{n:3d} {fixed:8d} {avg:13.1f} {2*n*log(n):10.1f}")
