# CLRS 16.4.1: TABLE-INSERT with doubling; cost 1 per elementary insertion.
class DynamicTable:
    def __init__(self):
        self.table = []                  # allocated slots: T.size = len(table)
        self.num = 0                     # T.num
        self.copies = 0

    def insert(self, x):
        size = len(self.table)
        if self.num == size:             # lines 1-9 (size 0 -> 1 slot)
            new = [None] * max(1, 2 * size)
            for j in range(self.num):    # line 6: copy every item
                new[j] = self.table[j]
                self.copies += 1
            self.table = new
        self.table[self.num] = x         # line 10
        self.num += 1                    # line 11

    def potential(self):                 # (16.4): 2(T.num - T.size/2)
        return 2 * self.num - len(self.table)

T = DynamicTable()
total = 0
print(" i  size  c_i  Phi  c_hat")
for i in range(1, 18):
    old, copies = T.potential(), T.copies
    T.insert(i)
    c = 1 + T.copies - copies
    total += c
    phi = T.potential()
    print(f"{i:2} {len(T.table):5} {c:4} {phi:4} {c + phi - old:6}")
    assert c + phi - old == (2 if i == 1 else 3) and phi >= 0
print("17 insertions: sum c =", total, "<= 3n =", 3 * 17)

# Figure 16.4: num_i, size_i, Phi_i for i = 0..32
T, rows = DynamicTable(), [(0, 0, 0)]
for i in range(1, 33):
    T.insert(i)
    rows.append((T.num, len(T.table), T.potential()))
print("size:", [s for _, s, _ in rows])
print("Phi: ", [p for _, _, p in rows])

# Not in CLRS: grow by a constant c slots instead of doubling.
def fixed_growth(n, c, first):
    size = num = copies = 0
    for _ in range(n):
        if num == size:
            if size:
                copies += num            # move every item to the new block
            size = size + c if size else first
        num += 1
    return n + copies                    # total actual cost

print("grow by 4, 32 insertions:", fixed_growth(32, 4, 4))
for n in (100, 200, 400, 800):
    T = DynamicTable()
    for i in range(n):
        T.insert(i)
    print(f"n = {n:3}: grow by 10 costs {fixed_growth(n, 10, 10):5},"
          f" doubling costs {n + T.copies:4}")
