// 矩陣鏈乘法（CLRS 14.2）：MATRIX-CHAIN-ORDER 與 PRINT-OPTIMAL-PARENS。
// 陣列索引與 CLRS 相同：A_i 的維度是 p[i-1] × p[i]，m、s 用 1..n（第 0 列、欄不用）。
#include <cassert>
#include <climits>
#include <cstdio>
#include <string>
#include <vector>

using Table = std::vector<std::vector<long long>>;

void matrixChainOrder(const std::vector<long long>& p, int n, Table& m, Table& s) {
    m.assign(n + 1, std::vector<long long>(n + 1, 0));       // CLRS 1–3：m[i][i] = 0
    s.assign(n + 1, std::vector<long long>(n + 1, 0));       // CLRS 1
    for (int l = 2; l <= n; ++l)                             // CLRS 4：鏈長 l
        for (int i = 1; i <= n - l + 1; ++i) {               // CLRS 5
            int j = i + l - 1;                               // CLRS 6
            m[i][j] = LLONG_MAX;                             // CLRS 7
            for (int k = i; k <= j - 1; ++k) {               // CLRS 8
                long long q = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j];   // CLRS 9
                if (q < m[i][j]) {                           // CLRS 10
                    m[i][j] = q;                             // CLRS 11
                    s[i][j] = k;                             // CLRS 12
                }
            }
        }
}                                                            // CLRS 13：m、s 由參數傳回

std::string printOptimalParens(const Table& s, int i, int j) {   // 回傳字串，不直接印
    if (i == j)                                              // CLRS 1
        return "A" + std::to_string(i);                      // CLRS 2
    int k = static_cast<int>(s[i][j]);
    return "(" + printOptimalParens(s, i, k)                 // CLRS 3–4
           + printOptimalParens(s, k + 1, j) + ")";          // CLRS 5–6
}

int main() {
    std::printf("((A1A2)A3)： %d  (A1(A2A3))： %d\n", 10 * 100 * 5 + 10 * 5 * 50, 100 * 5 * 50 + 10 * 100 * 50);

    std::vector<long long> p = {30, 35, 15, 5, 10, 20, 25};    // 圖 14.5
    int n = 6;
    Table m, s;
    matrixChainOrder(p, n, m, s);
    std::printf("m[i][j]（列 i、欄 j，1-index）\nj=  ");
    for (int j = 1; j <= n; ++j) std::printf("%7d", j);
    std::printf("\n");
    for (int i = 1; i <= n; ++i) {
        std::printf("i=%d ", i);
        for (int j = 1; j <= n; ++j)
            if (j < i) std::printf("%7s", "");
            else std::printf("%7lld", m[i][j]);
        std::printf("\n");
    }
    std::printf("s[i][j]\nj=  ");
    for (int j = 2; j <= n; ++j) std::printf("%3d", j);
    std::printf("\n");
    for (int i = 1; i <= n - 1; ++i) {
        std::printf("i=%d ", i);
        for (int j = 2; j <= n; ++j)
            if (j <= i) std::printf("%3s", "");
            else std::printf("%3lld", s[i][j]);
        std::printf("\n");
    }
    std::string par = printOptimalParens(s, 1, n);
    std::printf("m[1, 6] = %lld  括號： %s\n", m[1][n], par.c_str());
    assert(m[1][n] == 15125 && par == "((A1(A2A3))((A4A5)A6))");

    std::vector<long long> P(11, 0);                          // 式 (14.6)：括號方式數
    P[1] = 1;
    for (int k = 2; k <= 10; ++k)
        for (int t = 1; t < k; ++t) P[k] += P[t] * P[k - t];
    std::printf("P(1..10) = [");
    for (int k = 1; k <= 10; ++k) std::printf("%s%lld", k > 1 ? ", " : "", P[k]);
    std::printf("]\n");
    return 0;
}
