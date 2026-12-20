def max_heapify(A, i, size):
    l, r = 2*i + 1, 2*i + 2  # CLRS 1–2
    largest = i  # CLRS 5
    if l < size and A[l] > A[largest]:  # CLRS 3
        largest = l  # CLRS 4
    if r < size and A[r] > A[largest]:  # CLRS 6
        largest = r  # CLRS 7
    if largest != i:  # CLRS 8
        A[i], A[largest] = A[largest], A[i]  # CLRS 9
        max_heapify(A, largest, size)  # CLRS 10

def build_max_heap(A):
    for i in range(len(A)//2 - 1, -1, -1):  # CLRS 2
        max_heapify(A, i, len(A))  # CLRS 3

A = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]
build_max_heap(A)
print(A)
assert all(A[(i-1)//2] >= A[i] for i in range(1, len(A)))

def heapsort(A):
    build_max_heap(A)  # CLRS 1
    for i in range(len(A)-1, 0, -1):  # CLRS 2
        A[0], A[i] = A[i], A[0]  # CLRS 3
        max_heapify(A, 0, i)  # CLRS 4–5

import random
random.seed(211)
for n in range(100):
    data = [random.randrange(30) for _ in range(n)]
    A = data[:]
    heapsort(A)
    assert A == sorted(data)
print("100 heapsort tests passed")
