#include <iostream>
#include <vector>
#include <utility>
int main() {
    std::vector<std::pair<int, int>> edges{{1, 4}, {2, 6}};
    for (auto [v, w] : edges) {
        ++w;
        std::cout << v << ':' << w << '\n';
    }
    std::cout << edges[0].second << '\n';
    for (auto& [v, w] : edges) {
        w += 1;
    }
    for (const auto& [v, w] : edges) {
        std::cout << v << ':' << w << '\n';
    }
}
