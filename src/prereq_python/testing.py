import random

def swap_sort(a):
    a = a[:]
    swaps = 0
    for i in range(1, len(a)):
        j = i
        while j > 0 and a[j-1] > a[j]:
            a[j-1], a[j] = a[j], a[j-1]
            swaps += 1
            j -= 1
    return a, swaps

def brute(a):
    return sum(a[i] > a[j]
               for i in range(len(a))
               for j in range(i+1, len(a)))

print(swap_sort([3, 1, 2]))
rng = random.Random(211)
for _ in range(100):
    a = [rng.randint(-3, 3) for _ in range(rng.randint(0, 8))]
    result, swaps = swap_sort(a)
    assert result == sorted(a), a
    assert swaps == brute(a), a
print("100 random cases passed")
