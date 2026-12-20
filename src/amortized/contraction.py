# CLRS 16.4.2: double a full table; halve after a deletion leaves
# alpha < limit. Cost = elementary insertions/deletions + items copied.
from fractions import Fraction

def run(ops, limit):
    size = num = cost = resizes = 0
    for op in ops:
        if op == "I":
            if num == size:              # expand: copy num items
                cost += num
                resizes += size > 0
                size = max(1, 2 * size)
            num += 1
        else:
            num -= 1
            if num == 0:                 # empty table occupies no storage
                size = 0
            elif Fraction(num, size) < limit:
                size //= 2               # contract: copy num items
                cost += num
                resizes += 1
        cost += 1
    return cost, resizes

def thrash(n):                           # n a power of 2
    tail = ["I"] + ["D", "D", "I", "I"] * (n // 8)
    return ["I"] * (n // 2) + tail[: n // 2]

print(thrash(16))
for n in (16, 64, 256, 1024):
    c2, r2 = run(thrash(n), Fraction(1, 2))
    c4, r4 = run(thrash(n), Fraction(1, 4))
    print(f"n = {n:4}: halve at 1/2 costs {c2:6} ({r2:3} resizes),"
          f" halve at 1/4 costs {c4:4} ({r4} resizes)")
