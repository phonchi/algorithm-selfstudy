# CLRS 16.1: stack with MULTIPOP; one unit per elementary push or pop.
class Stack:
    def __init__(self):
        self.items = []          # top of stack = last item (0-indexed list)
        self.cost = 0

    def push(self, x):           # PUSH(S, x)
        self.items.append(x)
        self.cost += 1

    def pop(self):               # POP(S)
        x = self.items.pop()
        self.cost += 1
        return x

    def multipop(self, k):       # MULTIPOP(S, k)
        while self.items and k > 0:   # line 1: not STACK-EMPTY(S) and k > 0
            self.pop()                # line 2
            k -= 1                    # line 3

# Figure 16.1: (a) top 23, 17, 6, 39, 10, 47 (bottom)
S = Stack()
for x in [47, 10, 39, 6, 17, 23]:
    S.push(x)
print("(a)", S.items[::-1])
before = S.cost
S.multipop(4)
print("(b)", S.items[::-1], "cost", S.cost - before)
before = S.cost
S.multipop(7)
print("(c)", S.items[::-1], "cost", S.cost - before)

# n operations on an empty stack never cost more than 2n
s = Stack()
print(" n  total |  n  total")
for n in range(1, 17):
    if n % 4:
        s.push(n)
    else:
        s.multipop(5)
    print(f"{n:2} {s.cost:6}", end="\n" if n % 2 == 0 else " | ")
    assert s.cost <= 2 * n
