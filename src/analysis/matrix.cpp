#include <cassert>
#include <iostream>
#include <random>
#include <vector>

using Mat = std::vector<std::vector<long long>>;

Mat matrix_multiply(const Mat& A, const Mat& B) {
    int n = A.size();
    Mat C(n, std::vector<long long>(n, 0));
    for (int i = 0; i < n; ++i)       // CLRS 1
        for (int j = 0; j < n; ++j)   // CLRS 2
            for (int k = 0; k < n; ++k)   // CLRS 3
                C[i][j] += A[i][k] * B[k][j];  // CLRS 4
    return C;
}

void rec(const Mat& A, const Mat& B, Mat& C,
         int ar, int ac, int br, int bc, int cr, int cc, int n) {
    if (n == 1) {                     // CLRS 1–4
        C[cr][cc] += A[ar][ac] * B[br][bc];
        return;
    }
    int h = n / 2;                    // CLRS 5–6
    rec(A, B, C, ar, ac, br, bc, cr, cc, h);                 // 8
    rec(A, B, C, ar, ac, br, bc+h, cr, cc+h, h);             // 9
    rec(A, B, C, ar+h, ac, br, bc, cr+h, cc, h);             // 10
    rec(A, B, C, ar+h, ac, br, bc+h, cr+h, cc+h, h);         // 11
    rec(A, B, C, ar, ac+h, br+h, bc, cr, cc, h);             // 12
    rec(A, B, C, ar, ac+h, br+h, bc+h, cr, cc+h, h);         // 13
    rec(A, B, C, ar+h, ac+h, br+h, bc, cr+h, cc, h);         // 14
    rec(A, B, C, ar+h, ac+h, br+h, bc+h, cr+h, cc+h, h);     // 15
}

// n 為正的 2 的冪
Mat matrix_recursive(const Mat& A, const Mat& B) {
    int n = A.size();
    Mat C(n, std::vector<long long>(n, 0));
    rec(A, B, C, 0, 0, 0, 0, 0, 0, n);
    return C;
}

int main() {
    Mat A = {{1, 3}, {7, 5}}, B = {{6, 8}, {4, 2}};
    Mat C = matrix_recursive(A, B);
    assert(C == matrix_multiply(A, B));
    std::cout << "矩陣乘積：\n";
    for (const auto& row : C)
        std::cout << row[0] << ' ' << row[1] << '\n';

    std::mt19937 rng(211);
    std::uniform_int_distribution<int> value(-9, 9);
    for (int n : {1, 2, 4, 8, 16}) {
        for (int t = 0; t < 20; ++t) {
            Mat X(n, std::vector<long long>(n)), Y = X;
            for (auto& row : X)
                for (auto& entry : row) entry = value(rng);
            for (auto& row : Y)
                for (auto& entry : row) entry = value(rng);
            assert(matrix_recursive(X, Y) == matrix_multiply(X, Y));
        }
    }
    std::cout << "100 組隨機矩陣測試通過\n";
}
