# 最長單調遞增（非遞減）子序列，O(n^2) 版（CLRS Exercise 14.4-5；本頁補充）。
# L[i] = 以 a[i] 結尾的最長遞增子序列長度；prev[i] 記前一個元素的位置，供回溯。
import random
from itertools import combinations


def lis(a):
    n = len(a)
    L, prev = [1] * n, [None] * n
    for i in range(n):
        for j in range(i):                      # 所有能接在 a[i] 前面的 a[j]
            if a[j] <= a[i] and L[j] + 1 > L[i]:
                L[i], prev[i] = L[j] + 1, j
    if n == 0:
        return L, []
    k = max(range(n), key=lambda t: L[t])       # 結尾位置：L 最大者中最左邊的
    seq = []
    while k is not None:
        seq.append(a[k])
        k = prev[k]
    return L, seq[::-1]


a = [10, 9, 2, 5, 3, 7, 101, 18]
L, seq = lis(a)
print("L =", L)
print("一個 LIS：", seq, "長度", len(seq))

random.seed(1445)
for _ in range(200):
    a = [random.randint(0, 9) for _ in range(random.randint(0, 9))]
    best = max((k for k in range(len(a) + 1) for t in combinations(a, k)
                if all(x <= y for x, y in zip(t, t[1:]))), default=0)
    assert len(lis(a)[1]) == best
print("200 組隨機數列與窮舉相同")
