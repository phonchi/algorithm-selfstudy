def insertion_sort(A):
    """Sort list A in place (CLRS INSERTION-SORT, 0-indexed)."""
    n = len(A)
    for i in range(1, n):                # CLRS: for i = 2 to n
        key = A[i]
        # Insert A[i] into the sorted sublist A[0:i].
        j = i - 1
        while j >= 0 and A[j] > key:     # CLRS: j > 0
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key

A = [31, 41, 59, 26, 41, 58]
insertion_sort(A)
print(A)

def insertion_sort_bug(A):
    for i in range(1, len(A)):
        key = A[i]
        j = i - 1
        while j > 0 and A[j] > key:      # copied from CLRS
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key

A = [5, 2, 4, 6, 1, 3]
insertion_sort_bug(A)
print(A)                                 # no error, wrong answer
