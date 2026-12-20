# 最佳二元搜尋樹（CLRS 14.5）：OPTIMAL-BST。
# 機率以百分之一為單位存成整數，避免浮點誤差影響「t < e」的比較。
# Python 用左閉右開區間 [i, j) 表示 CLRS 的鍵 k_{i+1}..k_j：
#   空區間 [i, i) 只含虛擬鍵 d_i，成本與權重都是 q[i]（CLRS 的 e[i+1, i] = q_i）；
#   根 r 把 [i, j) 分成 [i, r) 與 [r+1, j)。


def optimal_bst(p, q):
    n = len(p)
    e = [[0] * (n + 1) for _ in range(n + 1)]           # CLRS 1
    w = [[0] * (n + 1) for _ in range(n + 1)]
    root = [[None] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):                              # CLRS 2
        e[i][i] = w[i][i] = q[i]                        # CLRS 3–4
    for length in range(1, n + 1):                      # CLRS 5：l
        for i in range(n - length + 1):                 # CLRS 6
            j = i + length                              # CLRS 7
            e[i][j] = float("inf")                      # CLRS 8
            w[i][j] = w[i][j-1] + p[j-1] + q[j]         # CLRS 9：式 (14.15)
            for r in range(i, j):                       # CLRS 10
                t = e[i][r] + e[r+1][j] + w[i][j]       # CLRS 11：式 (14.14)
                if t < e[i][j]:                         # CLRS 12
                    e[i][j] = t                         # CLRS 13
                    root[i][j] = r                      # CLRS 14
    return e, root                                      # CLRS 15


def describe(root, i, j, parent, side, out):            # 依 root 表寫出樹形
    if i == j:                                          # 空區間：虛擬鍵 d_i
        out.append(f"d{i} 是 k{parent} 的{side}子節點")
        return
    r = root[i][j]
    out.append(f"k{r+1} 是根" if parent is None else f"k{r+1} 是 k{parent} 的{side}子節點")
    describe(root, i, r, r + 1, "左", out)
    describe(root, r + 1, j, r + 1, "右", out)


p = [15, 10, 5, 10, 20]                                 # 圖 14.9：p_1..p_5（×0.01）
q = [5, 10, 5, 5, 5, 10]                                #         q_0..q_5（×0.01）
e, root = optimal_bst(p, q)
print("e[1, 5] =", e[0][5] / 100)
for i in range(5):
    print(f"root[{i+1}, {i+1}..5] =", [r + 1 for r in root[i][i+1:]])
assert e[0][5] == 275
lines = []
describe(root, 0, 5, None, "", lines)
print("\n".join(lines))
