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


import random

def radix_sort(A, d, base=10):
    place = 1
    for _ in range(d):  # CLRS 1
        A[:] = counting_sort(A, base-1,  # CLRS 2
                             lambda x: (x//place) % base)
        place *= base

A = [329, 457, 657, 839, 436, 720, 355]
radix_sort(A, 3)
print(A)

random.seed(215)
for n in range(100):
    data = [random.randrange(1000) for _ in range(n)]
    A = data[:]
    radix_sort(A, 3)
    assert A == sorted(data)
print("100 radix-sort tests passed")

def bucket_sort(A):
    n = len(A)
    buckets = [[] for _ in A]
    for x in A:
        buckets[int(n*x)].append(x)
    for b in buckets:
        for i in range(1, len(b)):
            key = b[i]
            j = i - 1
            while j >= 0 and b[j] > key:
                b[j+1] = b[j]
                j -= 1
            b[j+1] = key
    return [x for b in buckets for x in b]

print(bucket_sort([.78, .17, .39, .26, .72, .94, .21, .12, .23, .68]))
