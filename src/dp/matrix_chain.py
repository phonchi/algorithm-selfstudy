# 矩陣鏈乘法（CLRS 14.2）：MATRIX-CHAIN-ORDER 與 PRINT-OPTIMAL-PARENS。
# Python 的矩陣 i（0..n-1）是 CLRS 的 A_{i+1}，維度 p[i] × p[i+1]；
# 切在 k 的成本是 p[i] * p[k+1] * p[j+1]（CLRS 的 p_{i-1} p_k p_j）。


def matrix_chain_order(p):
    n = len(p) - 1
    m = [[0] * n for _ in range(n)]                   # CLRS 1–3：對角線 m[i][i] = 0
    s = [[None] * n for _ in range(n)]                # CLRS 1
    for length in range(2, n + 1):                    # CLRS 4：鏈長 l
        for i in range(n - length + 1):               # CLRS 5
            j = i + length - 1                        # CLRS 6
            m[i][j] = float("inf")                    # CLRS 7
            for k in range(i, j):                     # CLRS 8
                q = m[i][k] + m[k+1][j] + p[i] * p[k+1] * p[j+1]   # CLRS 9
                if q < m[i][j]:                       # CLRS 10
                    m[i][j] = q                       # CLRS 11
                    s[i][j] = k                       # CLRS 12
    return m, s                                       # CLRS 13


def print_optimal_parens(s, i, j):                    # 回傳字串，不直接印
    if i == j:                                        # CLRS 1
        return f"A{i+1}"                              # CLRS 2
    k = s[i][j]
    return ("(" + print_optimal_parens(s, i, k)       # CLRS 3–4
            + print_optimal_parens(s, k + 1, j) + ")")   # CLRS 5–6


print("((A1A2)A3)：", 10 * 100 * 5 + 10 * 5 * 50, " (A1(A2A3))：", 100 * 5 * 50 + 10 * 100 * 50)

p = [30, 35, 15, 5, 10, 20, 25]                       # 圖 14.5
m, s = matrix_chain_order(p)
n = len(p) - 1
print("m[i][j]（列 i、欄 j，1-index）")
print("j=  " + "".join(f"{j:>7}" for j in range(1, n + 1)))
for i in range(n):
    print(f"i={i+1}", "".join(f"{'':>7}" if j < i else f"{m[i][j]:>7}" for j in range(n)))
print("s[i][j]")
print("j=  " + "".join(f"{j:>3}" for j in range(2, n + 1)))
for i in range(n - 1):
    print(f"i={i+1}", "".join(f"{'':>3}" if j <= i else f"{s[i][j]+1:>3}" for j in range(1, n)))
print("m[1, 6] =", m[0][n-1], " 括號：", print_optimal_parens(s, 0, n - 1))
assert m[0][n-1] == 15125
assert print_optimal_parens(s, 0, n - 1) == "((A1(A2A3))((A4A5)A6))"

P = [0, 1]                                            # 式 (14.6)：括號方式數
for k in range(2, 11):
    P.append(sum(P[t] * P[k-t] for t in range(1, k)))
print("P(1..10) =", P[1:])
