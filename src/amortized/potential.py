# CLRS 16.3: potential method, c_hat_i = c_i + Phi(D_i) - Phi(D_{i-1})  (16.2)
def increment(A):
    i = 0
    while i < len(A) and A[i] == 1:
        A[i] = 0
        i += 1
    if i < len(A):
        A[i] = 1
        return i + 1
    return i

# Stack: Phi = number of objects
stack = []
ops = [("PUSH", 1), ("PUSH", 1), ("PUSH", 1), ("POP", 1),
       ("PUSH", 1), ("MULTIPOP", 4), ("PUSH", 1)]
print(" i  op           c  Phi  c_hat")
total_c = total_hat = 0
for i, (op, k) in enumerate(ops, 1):
    phi_old = len(stack)
    if op == "PUSH":
        stack.append(i)
        c = 1
    else:                                  # POP is MULTIPOP(S, 1)
        c = min(len(stack), k)
        del stack[len(stack) - c:]
    phi = len(stack)
    c_hat = c + phi - phi_old
    total_c, total_hat = total_c + c, total_hat + c_hat
    name = op if op != "MULTIPOP" else f"MULTIPOP({k})"
    print(f"{i:2}  {name:11} {c:2} {phi:4} {c_hat:6}")
assert total_hat == total_c + len(stack) - 0          # (16.3)
print("sum c_hat =", total_hat, "= sum c + Phi(D_n) - Phi(D_0) =",
      total_c, "+", len(stack), "- 0")

# Counter: Phi = b_i = number of 1-bits; c_hat_i <= 2
def run(start, n, k=8):
    A = [(start >> j) & 1 for j in range(k)]
    b0 = sum(A)
    total = 0
    for _ in range(n):
        before = sum(A)
        c = increment(A)
        assert c + sum(A) - before <= 2
        total += c
    bn = sum(A)
    return total, b0, bn

for start in (0b00000000, 0b10110111, 0b11111010):
    total, b0, bn = run(start, 16)
    print(f"start {start:08b}: sum c = {total:2}, b0 = {b0}, bn = {bn},"
          f" 2n - bn + b0 = {32 - bn + b0}")
    assert total <= 2 * 16 - bn + b0
