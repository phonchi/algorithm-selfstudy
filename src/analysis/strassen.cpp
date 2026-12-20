// strassen.cpp — CLRS 4e §4.2（n 為 2 的冪；子矩陣以複製方式切割，重在演算法結構）
#include <cassert>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>

using Mat = std::vector<std::vector<long long>>;

Mat add(const Mat& A, const Mat& B, long long sign = 1) {
    std::size_t n = A.size();
    Mat C(n, std::vector<long long>(n));
    for (std::size_t i = 0; i < n; ++i)
        for (std::size_t j = 0; j < n; ++j)
            C[i][j] = A[i][j] + sign * B[i][j];
    return C;
}

Mat quadrant(const Mat& A, std::size_t r, std::size_t c, std::size_t h) {
    Mat Q(h, std::vector<long long>(h));
    for (std::size_t i = 0; i < h; ++i)
        for (std::size_t j = 0; j < h; ++j) Q[i][j] = A[r + i][c + j];
    return Q;
}

Mat strassen(const Mat& A, const Mat& B, long long& count) {
    std::size_t n = A.size();
    if (n == 1) {
        ++count;
        return {{A[0][0] * B[0][0]}};
    }
    std::size_t h = n / 2;
    Mat A11 = quadrant(A, 0, 0, h), A12 = quadrant(A, 0, h, h),
        A21 = quadrant(A, h, 0, h), A22 = quadrant(A, h, h, h);
    Mat B11 = quadrant(B, 0, 0, h), B12 = quadrant(B, 0, h, h),
        B21 = quadrant(B, h, 0, h), B22 = quadrant(B, h, h, h);
    // 7 次遞迴乘法（取代直觀分治的 8 次）
    Mat P1 = strassen(A11, add(B12, B22, -1), count);
    Mat P2 = strassen(add(A11, A12), B22, count);
    Mat P3 = strassen(add(A21, A22), B11, count);
    Mat P4 = strassen(A22, add(B21, B11, -1), count);
    Mat P5 = strassen(add(A11, A22), add(B11, B22), count);
    Mat P6 = strassen(add(A12, A22, -1), add(B21, B22), count);
    Mat P7 = strassen(add(A11, A21, -1), add(B11, B12), count);
    Mat C11 = add(add(add(P5, P4), P6, 1), P2, -1);
    Mat C12 = add(P1, P2);
    Mat C21 = add(P3, P4);
    Mat C22 = add(add(P5, P1), add(P3, P7), -1);
    Mat C(n, std::vector<long long>(n));
    for (std::size_t i = 0; i < h; ++i)
        for (std::size_t j = 0; j < h; ++j) {
            C[i][j] = C11[i][j];         C[i][j + h] = C12[i][j];
            C[i + h][j] = C21[i][j];     C[i + h][j + h] = C22[i][j];
        }
    return C;
}

Mat matrix_multiply(const Mat& A, const Mat& B, long long& count) {
    int n = A.size();
    Mat C(n, std::vector<long long>(n, 0));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j)
            for (int k = 0; k < n; ++k) {
                C[i][j] += A[i][k] * B[k][j];
                ++count;
            }
    return C;
}

int main() {
    std::mt19937 rng(212);
    std::uniform_int_distribution<int> value(-9, 9);
    std::cout << " n   Strassen   triple loop\n";
    long long expected_strassen = 1, expected_naive = 1;
    for (int n : {1, 2, 4, 8, 16}) {
        long long count = 0, naive_count = 0;
        for (int t = 0; t < 20; ++t) {
            Mat A(n, std::vector<long long>(n)), B = A;
            for (auto& row : A)
                for (auto& entry : row) entry = value(rng);
            for (auto& row : B)
                for (auto& entry : row) entry = value(rng);
            count = naive_count = 0;
            assert(strassen(A, B, count) == matrix_multiply(A, B, naive_count));
            assert(count == expected_strassen && naive_count == expected_naive);
        }
        std::cout << std::setw(2) << n << ' ' << std::setw(10) << count
                  << ' ' << std::setw(13) << naive_count << '\n';
        expected_strassen *= 7;
        expected_naive *= 8;
    }
    std::cout << "100 組隨機矩陣測試通過\n";
}
