import random


def mat_add(A, B, sign=1):
    return [[a + sign * b for a, b in zip(ra, rb)]
            for ra, rb in zip(A, B)]


def split(M):
    h = len(M) // 2
    return ([row[:h] for row in M[:h]], [row[h:] for row in M[:h]],
            [row[:h] for row in M[h:]], [row[h:] for row in M[h:]])


def strassen(A, B, count):
    """n 為正的 2 的冪；count[0] 記錄基本情況的純量乘法。"""
    n = len(A)
    if n == 1:                         # 步驟 1
        count[0] += 1
        return [[A[0][0] * B[0][0]]]
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    # 步驟 2–3：S 矩陣加減法與七次遞迴乘法
    P1 = strassen(A11, mat_add(B12, B22, -1), count)
    P2 = strassen(mat_add(A11, A12), B22, count)
    P3 = strassen(mat_add(A21, A22), B11, count)
    P4 = strassen(A22, mat_add(B21, B11, -1), count)
    P5 = strassen(mat_add(A11, A22), mat_add(B11, B22), count)
    P6 = strassen(mat_add(A12, A22, -1), mat_add(B21, B22), count)
    P7 = strassen(mat_add(A11, A21, -1), mat_add(B11, B12), count)

    # 步驟 4：初始 C 為零，組合四個區塊
    C11 = mat_add(mat_add(P5, P4), mat_add(P6, P2, -1))
    C12 = mat_add(P1, P2)
    C21 = mat_add(P3, P4)
    C22 = mat_add(mat_add(P5, P1), mat_add(P3, P7), -1)
    top = [r1 + r2 for r1, r2 in zip(C11, C12)]
    bot = [r1 + r2 for r1, r2 in zip(C21, C22)]
    return top + bot


def matrix_multiply(A, B, count):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
                count[0] += 1
    return C


if __name__ == "__main__":
    random.seed(212)
    print(" n   Strassen   triple loop")
    for k in range(5):
        n = 2**k
        for _ in range(20):
            A = [[random.randint(-9, 9) for _ in range(n)]
                 for _ in range(n)]
            B = [[random.randint(-9, 9) for _ in range(n)]
                 for _ in range(n)]
            count = [0]
            naive_count = [0]
            assert strassen(A, B, count) == matrix_multiply(A, B, naive_count)
            assert count[0] == 7**k
            assert naive_count[0] == 8**k
        print(f"{n:2d} {count[0]:10d} {naive_count[0]:13d}")
    print("100 組隨機矩陣測試通過")
