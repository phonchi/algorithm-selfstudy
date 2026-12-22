def fib(n):
    if n <= 1:
        return n, 1
    a, ca = fib(n - 1)
    b, cb = fib(n - 2)
    return a + b, 1 + ca + cb

for n in range(6):
    value, calls = fib(n)
    print(n, value, calls)
