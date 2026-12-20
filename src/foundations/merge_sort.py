def merge(A, p, q, r):
    """Merge sorted A[p..q] and A[q+1..r] (inclusive, 0-indexed)."""
    L, R = A[p:q + 1], A[q + 1:r + 1]    # lines 1-7
    i = j = 0                            # lines 8-9
    k = p                                # line 10
    while i < len(L) and j < len(R):     # lines 12-18
        if L[i] <= R[j]:
            A[k] = L[i]; i += 1
        else:
            A[k] = R[j]; j += 1
        k += 1
    while i < len(L):                    # lines 20-23
        A[k] = L[i]; i += 1; k += 1
    while j < len(R):                    # lines 24-27
        A[k] = R[j]; j += 1; k += 1

def merge_sort(A, p, r):
    """Sort A[p..r] (inclusive, 0-indexed) like CLRS MERGE-SORT."""
    if p >= r:                           # zero or one element?
        return
    q = (p + r) // 2                     # floor((p + r) / 2)
    merge_sort(A, p, q)
    merge_sort(A, q + 1, r)
    merge(A, p, q, r)

A = [12, 3, 7, 9, 14, 6, 11, 2]
merge_sort(A, 0, len(A) - 1)             # CLRS: MERGE-SORT(A, 1, n)
print(A)
