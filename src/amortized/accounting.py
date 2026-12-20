# CLRS 16.2: accounting method. Credit = total charge - total actual cost.
class Stack:
    def __init__(self):
        self.items, self.cost = [], 0

    def push(self, x):
        self.items.append(x)
        self.cost += 1

    def pop(self):
        self.cost += 1
        return self.items.pop()

    def multipop(self, k):
        while self.items and k > 0:
            self.pop()
            k -= 1

def increment(A):
    i = 0
    while i < len(A) and A[i] == 1:
        A[i] = 0
        i += 1
    if i < len(A):
        A[i] = 1
        return i + 1
    return i

# Stack: charge PUSH 2, POP 0, MULTIPOP 0; every object carries 1 credit.
s = Stack()
credit = 0
print(" n  op         cost  credit  objects")
for n in range(1, 13):
    before = s.cost
    if n % 4:
        s.push(n)
        op, charge = "PUSH", 2
    else:
        s.multipop(5)
        op, charge = "MULTIPOP(5)", 0
    credit += charge - (s.cost - before)
    assert credit == len(s.items) >= 0          # inequality (16.1)
    print(f"{n:2}  {op:11} {s.cost - before:3} {credit:6} {len(s.items):7}")

# Counter: charge 2 when a 0-bit is set to 1; every 1-bit carries 1 credit.
A = [0] * 4
credit = 0
for n in range(1, 17):                          # 16 calls: wraps to 0000
    cost = increment(A)
    charge = 2 if any(A) else 0                 # no bit is set on overflow
    credit += charge - cost
    assert credit == sum(A) >= 0
print("credit after 16 increments of a 4-bit counter:", credit)
