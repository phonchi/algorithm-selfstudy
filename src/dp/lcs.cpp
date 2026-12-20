// 最長共同子序列（CLRS 14.4）：LCS-LENGTH 與 PRINT-LCS。
// c[i][j] 是前綴 X_i、Y_j 的 LCS 長度；X_i 的最後一個字元是 X[i-1]。
// b 表用 'D'、'U'、'L' 代表 CLRS 的 "↖"、"↑"、"←"。
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <set>
#include <string>
#include <vector>

using Table = std::vector<std::vector<int>>;
using Arrows = std::vector<std::string>;

void lcsLength(const std::string& X, const std::string& Y, Table& c, Arrows& b) {
    int m = static_cast<int>(X.size()), n = static_cast<int>(Y.size());
    b.assign(m + 1, std::string(n + 1, ' '));         // CLRS 1
    c.assign(m + 1, std::vector<int>(n + 1, 0));      // CLRS 1–5：邊界列、行都是 0
    for (int i = 1; i <= m; ++i)                      // CLRS 6
        for (int j = 1; j <= n; ++j) {                // CLRS 7
            if (X[i-1] == Y[j-1]) {                   // CLRS 8
                c[i][j] = c[i-1][j-1] + 1;            // CLRS 9
                b[i][j] = 'D';                        // CLRS 10
            } else if (c[i-1][j] >= c[i][j-1]) {      // CLRS 11
                c[i][j] = c[i-1][j];                  // CLRS 12
                b[i][j] = 'U';                        // CLRS 13
            } else {
                c[i][j] = c[i][j-1];                  // CLRS 14
                b[i][j] = 'L';                        // CLRS 15
            }
        }
}                                                     // CLRS 16：c、b 由參數傳回

std::string printLcs(const Arrows& b, const std::string& X, int i, int j) {   // 回傳字串
    if (i == 0 || j == 0)                             // CLRS 1
        return "";                                    // CLRS 2
    if (b[i][j] == 'D')                               // CLRS 3
        return printLcs(b, X, i - 1, j - 1) + X[i-1]; // CLRS 4–5
    if (b[i][j] == 'U')                               // CLRS 6
        return printLcs(b, X, i - 1, j);              // CLRS 7
    return printLcs(b, X, i, j - 1);                  // CLRS 8
}

const char* arrow(char a) {
    return a == 'D' ? "↖" : a == 'U' ? "↑" : a == 'L' ? "←" : " ";
}

std::set<std::string> subsequences(const std::string& s) {
    std::set<std::string> out;
    for (unsigned mask = 0; mask < (1u << s.size()); ++mask) {
        std::string t;
        for (std::size_t k = 0; k < s.size(); ++k)
            if (mask >> k & 1) t += s[k];
        out.insert(t);
    }
    return out;
}

int main() {
    std::string X = "ABCBDAB", Y = "BDCABA";          // 圖 14.8
    Table c; Arrows b;
    lcsLength(X, Y, c, b);
    std::printf("   %3s", " ");                       // 表頭：y_j
    for (char y : Y) std::printf(" %3c", y);
    std::printf("\n");
    for (std::size_t i = 0; i <= X.size(); ++i) {     // 每列開頭是 x_i
        std::printf("%2c ", i ? X[i-1] : ' ');
        for (std::size_t j = 0; j <= Y.size(); ++j)
            std::printf("%s%s%2d", j ? " " : "", arrow(b[i][j]), c[i][j]);
        std::printf("\n");
    }
    std::string z = printLcs(b, X, 7, 6);
    std::printf("LCS = %s 長度 %d\n", z.c_str(), c[7][6]);
    assert(z == "BCBA" && c[7][6] == 4);

    std::vector<std::string> strings;                 // 長度 0..4 的 A/B 字串兩兩窮舉
    for (int k = 0; k <= 4; ++k)
        for (unsigned mask = 0; mask < (1u << k); ++mask) {
            std::string t;
            for (int pos = k - 1; pos >= 0; --pos) t += (mask >> pos & 1) ? 'B' : 'A';
            strings.push_back(t);
        }
    for (const auto& x : strings)
        for (const auto& y : strings) {
            std::set<std::string> sx = subsequences(x), sy = subsequences(y);
            std::size_t best = 0;
            for (const auto& t : sx) if (sy.count(t)) best = std::max(best, t.size());
            lcsLength(x, y, c, b);
            std::string w = printLcs(b, x, static_cast<int>(x.size()), static_cast<int>(y.size()));
            assert(sx.count(w) && sy.count(w) && w.size() == best &&
                   static_cast<int>(best) == c[x.size()][y.size()]);
        }
    std::printf("%zu 組窮舉比對全部通過\n", strings.size() * strings.size());
    return 0;
}
