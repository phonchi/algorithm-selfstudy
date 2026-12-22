from functools import lru_cache
from dataclasses import dataclass
from fractions import Fraction

a = [2, 4, 6]
if (n := len(a)) > 0: print(n)

@lru_cache(maxsize=None)
def fib(n): return n if n < 2 else fib(n-1) + fib(n-2)
print(fib(5))

@dataclass
class Edge:
    u: str
    v: str
    w: int
print(Edge("a", "b", 3))

def twice(x): yield x; yield 2*x
print(list(twice(3)))
print(Fraction(1, 3) + Fraction(1, 6))
