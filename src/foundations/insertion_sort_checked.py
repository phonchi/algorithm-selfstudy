def insertion_sort_checked(A):
    """Insertion sort that asserts the loop invariant before every iteration."""
    original = A[:]
    for i in range(1, len(A)):
        # invariant: A[0:i] holds the elements originally in A[0:i], sorted
        assert A[:i] == sorted(original[:i])
        key = A[i]
        j = i - 1
        while j >= 0 and A[j] > key:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = key
    assert A == sorted(original)         # termination: i = n

insertion_sort_checked([5, 2, 4, 6, 1, 3])
print("invariant held at every iteration")
