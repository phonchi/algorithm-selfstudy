from math import log, log2, floor, ceil, comb, perm, isclose
from itertools import permutations, combinations
from fractions import Fraction

n = 8
assert isclose(log(8, 2), log(8) / log(2))
assert isclose(4 ** log2(8), 8 ** log2(4))
assert floor(-2.3) == -3 and ceil(-2.3) == -2
assert sum(range(1, n+1)) == n*(n+1)//2
assert sum(k*k for k in range(1, n+1)) == n*(n+1)*(2*n+1)//6
assert sum(2**k for k in range(n+1)) == 2**(n+1)-1
assert abs(sum(0.5**k for k in range(50))-2) < 1e-12
assert sum(1**k for k in range(n+1)) == n+1
assert (17).bit_length() == floor(log2(17))+1 == 5
h = sum(1/k for k in range(1, n+1))
assert sum(Fraction(1,k) for k in range(1,n+1)) == Fraction(761,280)
assert log(n+1) <= h <= 1+log(n)
assert sum(Fraction(1,k*(k+1)) for k in range(1,n+1)) == 1-Fraction(1,n+1)
assert len(list(permutations(range(5), 3))) == perm(5, 3)
assert len(list(combinations(range(5), 3))) == comb(5, 3)
assert sum(comb(5,k) for k in range(6)) == 2**5
assert sum(2**k for k in range(4)) == 2**4-1
assert len([(k//2,k) for k in range(2,16)]) == 15-1
samples = list(permutations(range(4)))
fixed = [sum(i == v for i,v in enumerate(s)) for s in samples]
assert Fraction(sum(s[:2] == (0,1) for s in samples),24) == Fraction(1,12)
assert Fraction(sum(s[0] == 0 for s in samples),24) * Fraction(sum(s[1] == 1 for s in samples),24) == Fraction(1,16)
assert sum(size-1 for size in (4,1,1)) == 6-3
assert Fraction(sum(fixed),len(samples)) == 1
assert Fraction(sum(v==0 for v in fixed),24) == Fraction(9,24)
assert Fraction(2,6)/Fraction(3,6) == Fraction(2,3)
a = [k*k for k in range(n+1)]
assert sum(a[k]-a[k-1] for k in range(1,n+1)) == a[n]-a[0]
x = [1,2,3,4,5,6]
y = [2*v for v in x]
assert Fraction(sum(u+v for u,v in zip(x,y)),6) == Fraction(sum(x),6)+Fraction(sum(y),6)
assert isclose(sum(k*0.25*0.75**(k-1) for k in range(1,200)),4)
assert sum(1 for i in range(2) for j in range(4) for k in range(3)) == 24
assert (17-5)%12 == 0
print("公式數值驗算全部通過")
print(f"H_8 = {h:.6f}")
print(f"固定點平均 = {sum(fixed)/len(samples):.6f}")
