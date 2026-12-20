// 序列對齊／編輯距離（依 KT 6.6 改寫；CLRS Problem 14-5 的特例）。
// D[i][j] = X 前 i 個字元與 Y 前 j 個字元的最小對齊成本；空格成本 gap（δ），
// 不同字元配對成本 mismatch（α），相同字元配對成本 0。
// substitute = false 表示不允許不同字元配對，只能插入、刪除。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <string>
#include <vector>

using Table = std::vector<std::vector<int>>;

Table alignment(const std::string& X, const std::string& Y, int gap = 1, int mismatch = 1,
                bool substitute = true) {
    std::size_t m = X.size(), n = Y.size();
    Table D(m + 1, std::vector<int>(n + 1, 0));
    for (std::size_t i = 0; i <= m; ++i) D[i][0] = static_cast<int>(i) * gap;   // 全對空格
    for (std::size_t j = 0; j <= n; ++j) D[0][j] = static_cast<int>(j) * gap;
    for (std::size_t i = 1; i <= m; ++i)
        for (std::size_t j = 1; j <= n; ++j) {
            int best = std::min(D[i-1][j] + gap, D[i][j-1] + gap);
            if (X[i-1] == Y[j-1])
                best = std::min(best, D[i-1][j-1]);
            else if (substitute)
                best = std::min(best, D[i-1][j-1] + mismatch);
            D[i][j] = best;
        }
    return D;
}

std::pair<std::string, std::string> alignTrace(const std::string& X, const std::string& Y, const Table& D,
                                               int gap = 1, int mismatch = 1, bool substitute = true) {
    std::size_t i = X.size(), j = Y.size();
    std::string top, bottom;
    while (i > 0 || j > 0) {                        // 從 (m, n) 走回 (0, 0)
        bool same = i > 0 && j > 0 && X[i-1] == Y[j-1];
        if (i > 0 && j > 0 && (same || substitute) &&
            D[i][j] == D[i-1][j-1] + (same ? 0 : mismatch)) {
            top += X[i-1]; bottom += Y[j-1];
            --i; --j;
        } else if (i > 0 && D[i][j] == D[i-1][j] + gap) {
            top += X[i-1]; bottom += '-';
            --i;
        } else {
            top += '-'; bottom += Y[j-1];
            --j;
        }
    }
    std::reverse(top.begin(), top.end());
    std::reverse(bottom.begin(), bottom.end());
    return {top, bottom};
}

int lcsLen(const std::string& X, const std::string& Y) {
    Table c(X.size() + 1, std::vector<int>(Y.size() + 1, 0));
    for (std::size_t i = 1; i <= X.size(); ++i)
        for (std::size_t j = 1; j <= Y.size(); ++j)
            c[i][j] = (X[i-1] == Y[j-1]) ? c[i-1][j-1] + 1 : std::max(c[i-1][j], c[i][j-1]);
    return c[X.size()][Y.size()];
}

int main() {
    std::string X = "kitten", Y = "sitting";        // 單位成本：Levenshtein 距離
    Table D = alignment(X, Y);
    auto tb = alignTrace(X, Y, D);
    std::cout << tb.first << '\n' << tb.second << '\n' << "距離 " << D[6][7] << '\n';
    assert(D[6][7] == 3);

    D = alignment("AC", "CA", 2, 3);                // δ = 2、α = 3
    tb = alignTrace("AC", "CA", D, 2, 3);
    std::cout << "AC 對 CA（δ=2, α=3）： " << D[2][2] << " （" << tb.first << " 對 " << tb.second << "）\n";

    X = "ABCBDAB"; Y = "BDCABA";                    // δ = 1、不允許替換
    D = alignment(X, Y, 1, 1, false);
    std::cout << "只准插入刪除： " << D[7][6] << " = m + n - 2L = "
              << X.size() + Y.size() - 2 * lcsLen(X, Y) << '\n';
    std::mt19937 gen(66);
    auto randomAB = [&gen]() {
        std::string s;
        int len = static_cast<int>(gen() % 9);
        for (int k = 0; k < len; ++k) s += "AB"[gen() % 2];
        return s;
    };
    for (int t = 0; t < 300; ++t) {
        X = randomAB(); Y = randomAB();
        int d = alignment(X, Y, 1, 1, false)[X.size()][Y.size()];
        assert(d == static_cast<int>(X.size() + Y.size()) - 2 * lcsLen(X, Y));
    }
    std::cout << "300 組隨機字串都滿足 D = m + n - 2L\n";
    return 0;
}
