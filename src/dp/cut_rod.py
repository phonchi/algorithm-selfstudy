# 鋼條切割（CLRS 14.1）：CUT-ROD、MEMOIZED-CUT-ROD、BOTTOM-UP-CUT-ROD、
# EXTENDED-BOTTOM-UP-CUT-ROD、PRINT-CUT-ROD-SOLUTION。
# 長度 i 的價格存在 p[i-1]（串列從長度 1 開始）；長度 n 本身仍當索引用，含 0。
NEG_INF = float("-inf")


def cut_rod(p, n):
    if n == 0:                                    # CLRS 1
        return 0                                  # CLRS 2
    q = NEG_INF                                   # CLRS 3
    for i in range(1, n + 1):                     # CLRS 4
        q = max(q, p[i-1] + cut_rod(p, n - i))    # CLRS 5
    return q                                      # CLRS 6


def memoized_cut_rod(p, n):
    r = [NEG_INF] * (n + 1)                       # CLRS 1–3：−∞ 代表「未知」
    return memoized_cut_rod_aux(p, n, r)          # CLRS 4


def memoized_cut_rod_aux(p, n, r):
    if r[n] >= 0:                                 # CLRS 1
        return r[n]                               # CLRS 2
    if n == 0:                                    # CLRS 3
        q = 0                                     # CLRS 4
    else:
        q = NEG_INF                               # CLRS 5
        for i in range(1, n + 1):                 # CLRS 6
            q = max(q, p[i-1] + memoized_cut_rod_aux(p, n - i, r))  # CLRS 7
    r[n] = q                                      # CLRS 8
    return q                                      # CLRS 9


def bottom_up_cut_rod(p, n):
    r = [0] * (n + 1)                             # CLRS 1–2
    for j in range(1, n + 1):                     # CLRS 3
        q = NEG_INF                               # CLRS 4
        for i in range(1, j + 1):                 # CLRS 5
            q = max(q, p[i-1] + r[j - i])         # CLRS 6
        r[j] = q                                  # CLRS 7
    return r[n]                                   # CLRS 8


def extended_bottom_up_cut_rod(p, n):
    r, s = [0] * (n + 1), [0] * (n + 1)           # CLRS 1–2（s[0] 不使用）
    for j in range(1, n + 1):                     # CLRS 3
        q = NEG_INF                               # CLRS 4
        for i in range(1, j + 1):                 # CLRS 5
            if q < p[i-1] + r[j - i]:             # CLRS 6
                q = p[i-1] + r[j - i]             # CLRS 7
                s[j] = i                          # CLRS 8
        r[j] = q                                  # CLRS 9
    return r, s                                   # CLRS 10


def print_cut_rod_solution(p, n):
    r, s = extended_bottom_up_cut_rod(p, n)       # CLRS 1
    pieces = []
    while n > 0:                                  # CLRS 2
        pieces.append(s[n])                       # CLRS 3（收集後一起印）
        n = n - s[n]                              # CLRS 4
    return pieces


p = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]          # 圖 14.1
r, s = extended_bottom_up_cut_rod(p, 10)
print("r[0..10] =", r)
print("s[1..10] =", s[1:])
assert r == [0, 1, 5, 8, 10, 13, 17, 18, 22, 25, 30]
assert s[1:] == [1, 2, 3, 2, 2, 6, 1, 2, 3, 10]
for n in (4, 7, 10):
    print(f"n = {n:2d}：切成", print_cut_rod_solution(p, n), "收益", r[n])
for n in range(11):
    assert cut_rod(p, n) == memoized_cut_rod(p, n) == bottom_up_cut_rod(p, n) == r[n]
print("CUT-ROD、MEMOIZED、BOTTOM-UP 在 n = 0..10 的答案相同")
