# Section 34.3-34.4: the circuit of Figure 34.8(a), wires x1..x10 as in Figure 34.10.
from itertools import product

GATES = [(4, "NOT", (3,)), (5, "OR", (1, 2)), (6, "NOT", (4,)),
         (7, "AND", (1, 2, 4)), (8, "OR", (5, 6)), (9, "OR", (6, 7)),
         (10, "AND", (7, 8, 9))]          # (output wire, gate, input wires)
OUT = 10                                  # GATES is in topological order

def gate(kind, vals):
    if kind == "NOT":
        return 1 - vals[0]
    if kind == "AND":
        return int(all(vals))
    return int(any(vals))                 # OR

def evaluate(x1, x2, x3):                 # value on every wire
    w = {1: x1, 2: x2, 3: x3}
    for out, kind, ins in GATES:
        w[out] = gate(kind, [w[i] for i in ins])
    return w

# CIRCUIT-SAT by brute force: up to 2^k assignments for k inputs.
sat = [bits for bits in product([0, 1], repeat=3) if evaluate(*bits)[OUT] == 1]
print("satisfying inputs:", sat)

# Lemma 34.5: the certificate gives a value on each wire; check every gate.
def verify_wires(cert):
    return (all(cert[out] == gate(kind, [cert[i] for i in ins])
                for out, kind, ins in GATES) and cert[OUT] == 1)

cert = evaluate(1, 1, 0)
print("wires:", [cert[i] for i in range(1, 11)], verify_wires(cert))
bad = dict(cert)
bad[7] = 0                                # a wrong value on wire x7
print("tampered certificate accepted?", verify_wires(bad))

# Theorem 34.9: one variable per wire, phi = x10 AND (x_out <-> gate(inputs))...
def phi(w):
    return w[OUT] == 1 and all(w[out] == gate(kind, [w[i] for i in ins])
                               for out, kind, ins in GATES)

count = sum(phi(dict(zip(range(1, 11), bits)))
            for bits in product([0, 1], repeat=10))
print("satisfying assignments of phi:", count, "= satisfying circuit inputs:", len(sat))

# Why not substitute each gate's formula into its parent?  Fan-out 2 doubles it.
def tree_size(depth):                     # g_i = AND(g_{i-1}, g_{i-1}), g_0 = x
    return 1 if depth == 0 else 2 * tree_size(depth - 1) + 1
print("gates:", list(range(1, 11)))
print("tree formula size:", [tree_size(d) for d in range(1, 11)])
