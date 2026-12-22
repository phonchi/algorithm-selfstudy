#include <iostream>
#include <utility>
#include <tuple>
struct Edge {
    int from;
    int to;
    int weight;
};
int main() {
    Edge e{0, 2, 7};
    std::tuple<int, int, int> t{0, 2, 7};
    auto [u, v, w] = t;
    std::cout << u << ' ' << v << ' ' << w << '\n';
    std::pair<int, int> candidate{3 + e.weight, e.to};
    std::cout << candidate.first << ' ' << candidate.second << '\n';
}
