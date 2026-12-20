# 最長共同子序列（CLRS 14.4）：LCS-LENGTH 與 PRINT-LCS。
# c[i][j] 保留 CLRS 的前綴長度意義；X_i 的最後一個字元是 X[i-1]。
# b 表用 "D"、"U"、"L" 代表 CLRS 的 "↖"、"↑"、"←"。
from itertools import combinations, product


def lcs_length(X, Y):
    m, n = len(X), len(Y)
    b = [[""] * (n + 1) for _ in range(m + 1)]    # CLRS 1（每列各自一個串列）
    c = [[0] * (n + 1) for _ in range(m + 1)]     # CLRS 1–5：邊界列、行都是 0
    for i in range(1, m + 1):                     # CLRS 6
        for j in range(1, n + 1):                 # CLRS 7
            if X[i-1] == Y[j-1]:                  # CLRS 8
                c[i][j] = c[i-1][j-1] + 1         # CLRS 9
                b[i][j] = "D"                     # CLRS 10
            elif c[i-1][j] >= c[i][j-1]:          # CLRS 11
                c[i][j] = c[i-1][j]               # CLRS 12
                b[i][j] = "U"                     # CLRS 13
            else:
                c[i][j] = c[i][j-1]               # CLRS 14
                b[i][j] = "L"                     # CLRS 15
    return c, b                                   # CLRS 16


def print_lcs(b, X, i, j):                        # 回傳字串，不直接印
    if i == 0 or j == 0:                          # CLRS 1
        return ""                                 # CLRS 2
    if b[i][j] == "D":                            # CLRS 3
        return print_lcs(b, X, i - 1, j - 1) + X[i-1]   # CLRS 4–5
    if b[i][j] == "U":                            # CLRS 6
        return print_lcs(b, X, i - 1, j)          # CLRS 7
    return print_lcs(b, X, i, j - 1)              # CLRS 8


X, Y = "ABCBDAB", "BDCABA"                        # 圖 14.8
c, b = lcs_length(X, Y)
ARROW = {"D": "↖", "U": "↑", "L": "←", "": " "}
print("   " + " ".join(f"{y:>3}" for y in " " + Y))      # 表頭：y_j
for i in range(len(X) + 1):                             # 每列開頭是 x_i
    row = " ".join(f"{ARROW[b[i][j]]}{c[i][j]:>2}" for j in range(len(Y) + 1))
    print(f"{(' ' + X)[i]:>2} " + row)
z = print_lcs(b, X, len(X), len(Y))
print("LCS =", z, "長度", c[-1][-1])
assert z == "BCBA" and c[-1][-1] == 4


def subsequences(s):
    return {"".join(t) for k in range(len(s) + 1) for t in combinations(s, k)}


strings = ["".join(t) for k in range(5) for t in product("AB", repeat=k)]
for x in strings:                                 # 長度 0..4 的 A/B 字串兩兩窮舉
    for y in strings:
        common = subsequences(x) & subsequences(y)
        c, b = lcs_length(x, y)
        z = print_lcs(b, x, len(x), len(y))
        assert z in common and len(z) == c[-1][-1] == max(map(len, common))
print(len(strings) ** 2, "組窮舉比對全部通過")
