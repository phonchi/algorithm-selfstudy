# CLRS 31.6: MODULAR-EXPONENTIATION (recursive repeated squaring); Figure 31.4.
levels = []                 # (b, d, returned value) of every call, innermost first

def record(b, d, value):
    levels.append((b, d, value))
    return value

def modular_exponentiation(a, b, n):
    """a^b mod n for b >= 0, n >= 1."""
    if b == 0:                                               # line 1
        return record(b, None, 1)                            # line 2
    elif b % 2 == 0:                                         # line 3
        d = modular_exponentiation(a, b // 2, n)             # line 4: b is even
        return record(b, d, (d * d) % n)                     # line 5
    else:
        d = modular_exponentiation(a, b - 1, n)              # line 6: b is odd
        return record(b, d, (a * d) % n)                     # line 7

# Figure 31.4: a = 7, b = 560, n = 561
r = modular_exponentiation(7, 560, 561)
fig = levels[::-1]                                           # outermost call first
print("b       ", " ".join(f"{b:>3}" for b, d, v in fig))
print("d       ", " ".join(f"{'-' if d is None else d:>3}" for b, d, v in fig))
print("returned", " ".join(f"{v:>3}" for b, d, v in fig))
print("MODULAR-EXPONENTIATION(7, 560, 561) =", r, "  pow:", pow(7, 560, 561))

# beta-bit exponent: between beta and 2*beta - 1 recursive calls
print(f"{'b':>7} {'binary':>20} {'beta':>4} {'ones':>4} {'calls':>5}")
for b in [560, 512, 1023, 65537, 10**6]:
    levels.clear()
    assert modular_exponentiation(3, b, 1000003) == pow(3, b, 1000003)
    beta, ones = b.bit_length(), bin(b).count("1")
    calls = len(levels) - 1                                  # all calls but the outermost
    assert calls == beta + ones - 1 and beta <= calls <= 2 * beta - 1
    print(f"{b:>7} {bin(b)[2:]:>20} {beta:>4} {ones:>4} {calls:>5}")
