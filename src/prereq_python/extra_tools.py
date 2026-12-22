from itertools import combinations, permutations, product
from bisect import bisect_right

print(list(combinations("AB", 2)))
print(list(permutations("AB", 2)))
print(list(product("AB", repeat=2)))
print(pow(10, 4, 13))
print((13).bit_count())
ends = [2, 4, 4, 7]
print(bisect_right(ends, 4, 0, 3))
