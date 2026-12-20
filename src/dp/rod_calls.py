# 呼叫次數實驗（CLRS 式 14.3–14.4）：樸素遞迴 T(n) = 2^n，記憶化 1 + n(n+1)/2。
# 刻意只模擬呼叫結構、不算收益：每次呼叫 visit(j) 都對 j' = 0..j-1 再呼叫一次。


def count_calls(n, memo):
    calls, seen = 0, set()

    def visit(j):
        nonlocal calls
        calls += 1
        if memo and j in seen:          # 記憶化：算過的長度直接查表返回
            return
        for i in range(j):              # 剩餘長度 j - 1, ..., 0 各呼叫一次
            visit(i)
        seen.add(j)

    visit(n)
    return calls


print(" n      樸素    記憶化")
for n in (5, 10, 15, 20):
    a, b = count_calls(n, False), count_calls(n, True)
    assert a == 2**n and b == 1 + n * (n + 1) // 2
    print(f"{n:2d} {a:9d} {b:9d}")
