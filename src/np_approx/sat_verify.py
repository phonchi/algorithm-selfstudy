# Section 34.4: SAT, the three steps of SAT <=_P 3-CNF-SAT, and a CNF verifier.
from itertools import product

imp = lambda a, b: int((not a) or b)       # ->
iff = lambda a, b: int(a == b)             # <->

def phi(x1, x2, x3, x4):                   # formula (34.2) / (34.3)
    return int((imp(x1, x2) or not (iff(1 - x1, x3) or x4)) and not x2)

print("phi(0, 0, 1, 1) =", phi(0, 0, 1, 1))          # equation (34.2)
sat_phi = [a for a in product([0, 1], repeat=4) if phi(*a)]
print("satisfying assignments of phi:", len(sat_phi))

# Step 1 (Figure 34.11): one variable y_i per internal node of the parse tree.
def phi1(x1, x2, x3, x4, y1, y2, y3, y4, y5, y6):
    return int(y1 and iff(y1, y2 and not x2) and iff(y2, y3 or y4)
               and iff(y3, imp(x1, x2)) and iff(y4, not y5)
               and iff(y5, y6 or x4) and iff(y6, iff(1 - x1, x3)))
print("satisfying assignments of phi':",
      sum(phi1(*a) for a in product([0, 1], repeat=10)))

# Step 2 (Figure 34.12): the rows of y1 <-> (y2 AND NOT x2) that give 0.
clause = lambda y1, y2, x2: iff(y1, y2 and not x2)
zero_rows = [r for r in product([1, 0], repeat=3) if not clause(*r)]
print("rows with value 0:", zero_rows)
# Exclude each zero row: complement every literal of that row.
cnf = [[(name, bit == 0) for name, bit in zip(("y1", "y2", "x2"), r)]
       for r in zero_rows]                 # (variable, positive?)
show = lambda C: "(" + " v ".join(("" if pos else "~") + v for v, pos in C) + ")"
print("phi1'' =", " ^ ".join(show(C) for C in cnf))
def cnf_value(cnf, env):
    return int(all(any(env[v] == pos for v, pos in C) for C in cnf))
assert all(cnf_value(cnf, dict(y1=a, y2=b, x2=c)) == clause(a, b, c)
           for a, b, c in product([0, 1], repeat=3))

# Step 3: pad short clauses with the auxiliary variables p and q.
for l1, l2, p in product([0, 1], repeat=3):
    assert ((l1 or l2 or p) and (l1 or l2 or not p)) == (l1 or l2)
for l, p, q in product([0, 1], repeat=3):
    four = ((l or p or q) and (l or p or not q)
            and (l or not p or q) and (l or not p or not q))
    assert four == l
print("padding preserves every clause: True")

# A 3-CNF verifier: literal j means x_j, -j means NOT x_j.
def cnf_verify(F, bits):
    return all(any(bits[abs(x) - 1] == (x > 0) for x in C) for C in F)

def brute_sat(F, n):
    return next((B for B in product([False, True], repeat=n)
                 if cnf_verify(F, B)), None)

F = [(1, -2, -3), (-1, 2, 3), (1, 2, 3)]  # the formula of Figure 34.14
B = brute_sat(F, 3)
print(B, cnf_verify(F, B))
