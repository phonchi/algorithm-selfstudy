// 只求 LCS 長度、只留兩列（CLRS 14.4「Improving the code」與 Exercise 14.4-4 的前半）。
// 讓較短的序列當欄，空間 O(min(m, n))；時間仍是 Θ(mn)。只剩長度，無法再沿箭頭回溯。
#include <algorithm>
#include <cassert>
#include <iostream>
#include <random>
#include <string>
#include <vector>

int lcsLenTwoRows(std::string X, std::string Y) {
    if (Y.size() > X.size()) std::swap(X, Y);            // 讓 Y 是較短的序列
    std::vector<int> prev(Y.size() + 1, 0), cur(Y.size() + 1, 0);   // 第 i-1 列與第 i 列
    for (std::size_t i = 1; i <= X.size(); ++i) {
        cur[0] = 0;
        for (std::size_t j = 1; j <= Y.size(); ++j)
            cur[j] = (X[i-1] == Y[j-1]) ? prev[j-1] + 1 : std::max(prev[j], cur[j-1]);
        std::swap(prev, cur);
    }
    return prev[Y.size()];
}

int lcsLenFull(const std::string& X, const std::string& Y) {   // 對照組：整張 c 表
    std::vector<std::vector<int>> c(X.size() + 1, std::vector<int>(Y.size() + 1, 0));
    for (std::size_t i = 1; i <= X.size(); ++i)
        for (std::size_t j = 1; j <= Y.size(); ++j)
            c[i][j] = (X[i-1] == Y[j-1]) ? c[i-1][j-1] + 1 : std::max(c[i-1][j], c[i][j-1]);
    return c[X.size()][Y.size()];
}

int main() {
    std::string S1 = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA";    // CLRS 14.4 開頭的兩段 DNA
    std::string S2 = "GTCGTTCGGAATGCCGTTGCTCTGTAAA";
    std::string S3 = "GTCGTCGGAAGCCGGCCGAA";             // 書上給的一個 LCS
    std::cout << "圖 14.8： " << lcsLenTwoRows("ABCBDAB", "BDCABA") << '\n';
    std::cout << "S1、S2： " << lcsLenTwoRows(S1, S2) << " （書上的 S3 長 " << S3.size() << "）\n";
    std::mt19937 gen(14);
    auto randomDna = [&gen]() {
        std::string s;
        int len = static_cast<int>(gen() % 13);
        for (int k = 0; k < len; ++k) s += "ACGT"[gen() % 4];
        return s;
    };
    for (int t = 0; t < 300; ++t) {
        std::string X = randomDna(), Y = randomDna();
        assert(lcsLenTwoRows(X, Y) == lcsLenFull(X, Y));
    }
    std::cout << "300 組隨機字串與整張表的結果相同\n";
    return 0;
}
