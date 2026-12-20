# 只求 LCS 長度、只留兩列（CLRS 14.4「Improving the code」與 Exercise 14.4-4 的前半）。
# 讓較短的序列當欄，空間 O(min(m, n))；時間仍是 Θ(mn)。只剩長度，無法再沿箭頭回溯。
import random


def lcs_len_two_rows(X, Y):
    if len(Y) > len(X):
        X, Y = Y, X                       # 讓 Y 是較短的序列
    prev = [0] * (len(Y) + 1)             # 第 i-1 列
    for i in range(1, len(X) + 1):
        cur = [0] * (len(Y) + 1)          # 第 i 列，cur[0] = 0
        for j in range(1, len(Y) + 1):
            if X[i-1] == Y[j-1]:
                cur[j] = prev[j-1] + 1
            else:
                cur[j] = max(prev[j], cur[j-1])
        prev = cur
    return prev[-1]


def lcs_len_full(X, Y):                   # 對照組：整張 c 表
    c = [[0] * (len(Y) + 1) for _ in range(len(X) + 1)]
    for i in range(1, len(X) + 1):
        for j in range(1, len(Y) + 1):
            c[i][j] = c[i-1][j-1] + 1 if X[i-1] == Y[j-1] else max(c[i-1][j], c[i][j-1])
    return c[-1][-1]


S1 = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"           # CLRS 14.4 開頭的兩段 DNA
S2 = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
print("圖 14.8：", lcs_len_two_rows("ABCBDAB", "BDCABA"))
S3 = "GTCGTCGGAAGCCGGCCGAA"                    # 書上給的一個 LCS
print("S1、S2：", lcs_len_two_rows(S1, S2), f"（書上的 S3 長 {len(S3)}）")
random.seed(14)
for _ in range(300):
    X = "".join(random.choice("ACGT") for _ in range(random.randint(0, 12)))
    Y = "".join(random.choice("ACGT") for _ in range(random.randint(0, 12)))
    assert lcs_len_two_rows(X, Y) == lcs_len_full(X, Y)
print("300 組隨機字串與整張表的結果相同")
