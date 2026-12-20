import random


def merge_count(A, p, q, r):
    # CLRS MERGE lines 1–7: copy the two sorted subarrays.
    L, R = A[p:q + 1], A[q + 1:r + 1]
    # Lines 8–10: Python indices start at 0.
    i = j = 0
    k, count = p, 0
    while i < len(L) and j < len(R):  # Lines 12–18
        if L[i] <= R[j]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1
            count += len(L) - i       # Added after line 17
        k += 1
    A[k:r + 1] = L[i:] + R[j:]       # Lines 20–27
    return count


def sort_and_count(A, p, r):
    if p >= r:
        return 0
    q = (p + r) // 2
    left = sort_and_count(A, p, q)
    right = sort_and_count(A, q + 1, r)
    cross = merge_count(A, p, q, r)
    return left + right + cross


def brute_count(A):
    return sum(A[i] > A[j] for i in range(len(A))
               for j in range(i + 1, len(A)))


if __name__ == "__main__":
    A = [2, 3, 8, 6, 1]
    print("brute force:", brute_count(A))
    print("inversions:", sort_and_count(A, 0, len(A) - 1))
    print("sorted:", A)

    random.seed(213)
    for _ in range(1000):
        data = [random.randint(-10, 10)
                for _ in range(random.randint(0, 40))]
        A = data[:]
        assert sort_and_count(A, 0, len(A) - 1) == brute_count(data)
        assert A == sorted(data)
    print("1000 random inversion tests passed")
