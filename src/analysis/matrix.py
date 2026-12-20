import random


def matrix_multiply(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):            # CLRS 1
        for j in range(n):        # CLRS 2
            for k in range(n):    # CLRS 3
                C[i][j] += A[i][k] * B[k][j]  # CLRS 4
    return C


def matrix_recursive(A, B):
    """n 為正的 2 的冪；以位移表示子矩陣。"""
    n = len(A)
    C = [[0] * n for _ in range(n)]

    def rec(ar, ac, br, bc, cr, cc, size):
        if size == 1:             # CLRS 1–4
            C[cr][cc] += A[ar][ac] * B[br][bc]
            return
        h = size // 2             # CLRS 5–6：索引切割
        # CLRS 7–15：依照四個 C 區塊累加八個乘積
        rec(ar, ac, br, bc, cr, cc, h)                 # 8
        rec(ar, ac, br, bc+h, cr, cc+h, h)             # 9
        rec(ar+h, ac, br, bc, cr+h, cc, h)             # 10
        rec(ar+h, ac, br, bc+h, cr+h, cc+h, h)         # 11
        rec(ar, ac+h, br+h, bc, cr, cc, h)             # 12
        rec(ar, ac+h, br+h, bc+h, cr, cc+h, h)         # 13
        rec(ar+h, ac+h, br+h, bc, cr+h, cc, h)         # 14
        rec(ar+h, ac+h, br+h, bc+h, cr+h, cc+h, h)     # 15

    rec(0, 0, 0, 0, 0, 0, n)
    return C


if __name__ == "__main__":
    A = [[1, 3], [7, 5]]
    B = [[6, 8], [4, 2]]
    print("三重迴圈：", matrix_multiply(A, B))
    print("索引分治：", matrix_recursive(A, B))

    random.seed(211)
    for n in (1, 2, 4, 8, 16):
        for _ in range(20):
            A = [[random.randint(-9, 9) for _ in range(n)]
                 for _ in range(n)]
            B = [[random.randint(-9, 9) for _ in range(n)]
                 for _ in range(n)]
            assert matrix_recursive(A, B) == matrix_multiply(A, B)
    print("100 組隨機矩陣測試通過")
