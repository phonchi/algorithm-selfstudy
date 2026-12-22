def run():
    calls = 0
    def total(n):
        nonlocal calls
        calls += 1
        if n == 0:
            return 0
        return n + total(n - 1)
    print(total(3))
    print(calls)
run()
