#include <iostream>
#include <queue>
#include <vector>
#include <string>

// 偏好以 0-index 表示，女方求婚，rank[m][w] 越小越好。
std::vector<int> galeShapley(const std::vector<std::vector<int>>& women,
                            const std::vector<std::vector<int>>& men) {
    int n = static_cast<int>(women.size());
    std::vector<std::vector<int>> rank(n, std::vector<int>(n));
    for (int m = 0; m < n; ++m)
        for (int k = 0; k < n; ++k)
            rank[m][men[m][k]] = k;
    std::vector<int> next(n, 0), fiance(n, -1);
    std::queue<int> free;
    for (int w = 0; w < n; ++w) free.push(w); // line 1
    while (!free.empty()) {                  // line 2
        int w = free.front();
        free.pop();
        int m = women[w][next[w]++];        // line 3
        if (fiance[m] == -1) {              // lines 4–5
            fiance[m] = w;
        } else if (rank[m][w] < rank[m][fiance[m]]) { // lines 6–8
            free.push(fiance[m]);
            fiance[m] = w;
        } else {                            // line 9
            free.push(w);
        }
    }
    return fiance;                          // line 10
}

int main() {
    const std::vector<std::string> W = {"Wanda", "Emma", "Lacey", "Karen"};
    const std::vector<std::string> M = {"Oscar", "Davis", "Brent", "Hank"};
    const std::vector<std::vector<int>> women = {
        {2, 3, 0, 1}, {1, 3, 0, 2}, {2, 1, 3, 0}, {2, 3, 1, 0}
    };
    const std::vector<std::vector<int>> men = {
        {0, 3, 2, 1}, {0, 2, 3, 1}, {2, 3, 0, 1}, {2, 0, 1, 3}
    };
    auto fiance = galeShapley(women, men);
    for (int m = 0; m < 4; ++m)
        std::cout << W[fiance[m]] << "-" << M[m] << '\n';
}
