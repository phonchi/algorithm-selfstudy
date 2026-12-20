# 序列對齊／編輯距離（依 KT 6.6 改寫；CLRS Problem 14-5 的特例）。
# D[i][j] = X 前 i 個字元與 Y 前 j 個字元的最小對齊成本；空格成本 gap（δ），
# 不同字元配對成本 mismatch（α），相同字元配對成本 0。
# substitute=False 表示不允許不同字元配對，只能插入、刪除。
import random


def alignment(X, Y, gap=1, mismatch=1, substitute=True):
    m, n = len(X), len(Y)
    D = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        D[i][0] = i * gap                     # X 的前 i 個字元全對空格
    for j in range(n + 1):
        D[0][j] = j * gap
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            best = min(D[i-1][j] + gap, D[i][j-1] + gap)
            if X[i-1] == Y[j-1]:
                best = min(best, D[i-1][j-1])
            elif substitute:
                best = min(best, D[i-1][j-1] + mismatch)
            D[i][j] = best
    return D


def align_trace(X, Y, D, gap=1, mismatch=1, substitute=True):
    i, j, top, bottom = len(X), len(Y), [], []
    while i > 0 or j > 0:                     # 從 (m, n) 走回 (0, 0)
        if i > 0 and j > 0 and (X[i-1] == Y[j-1] or substitute) and \
                D[i][j] == D[i-1][j-1] + (0 if X[i-1] == Y[j-1] else mismatch):
            top.append(X[i-1]); bottom.append(Y[j-1])
            i, j = i - 1, j - 1
        elif i > 0 and D[i][j] == D[i-1][j] + gap:
            top.append(X[i-1]); bottom.append("-")
            i -= 1
        else:
            top.append("-"); bottom.append(Y[j-1])
            j -= 1
    return "".join(reversed(top)), "".join(reversed(bottom))


def lcs_len(X, Y):
    c = [[0] * (len(Y) + 1) for _ in range(len(X) + 1)]
    for i in range(1, len(X) + 1):
        for j in range(1, len(Y) + 1):
            c[i][j] = c[i-1][j-1] + 1 if X[i-1] == Y[j-1] else max(c[i-1][j], c[i][j-1])
    return c[-1][-1]


X, Y = "kitten", "sitting"                    # 單位成本：Levenshtein 距離
D = alignment(X, Y)
top, bottom = align_trace(X, Y, D)
print(top)
print(bottom)
print("距離", D[-1][-1])
assert D[-1][-1] == 3

D = alignment("AC", "CA", gap=2, mismatch=3)  # δ = 2、α = 3
top, bottom = align_trace("AC", "CA", D, 2, 3)
print("AC 對 CA（δ=2, α=3）：", D[-1][-1], f"（{top} 對 {bottom}）")

X, Y = "ABCBDAB", "BDCABA"                    # δ = 1、不允許替換
D = alignment(X, Y, substitute=False)
print("只准插入刪除：", D[-1][-1], "= m + n - 2L =", len(X) + len(Y) - 2 * lcs_len(X, Y))
random.seed(66)
for _ in range(300):
    X = "".join(random.choice("AB") for _ in range(random.randint(0, 8)))
    Y = "".join(random.choice("AB") for _ in range(random.randint(0, 8)))
    assert alignment(X, Y, substitute=False)[-1][-1] == len(X) + len(Y) - 2 * lcs_len(X, Y)
print("300 組隨機字串都滿足 D = m + n - 2L")
