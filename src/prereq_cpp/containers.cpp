#include <algorithm>
#include <functional>
#include <iostream>
#include <map>
#include <unordered_map>
#include <queue>
#include <vector>
#include <utility>
int main() {
    std::vector<std::pair<int, int>> a{{0,4},{1,1},{2,2}};
    std::sort(a.begin(), a.end(), [](const auto& x, const auto& y) {
        return x.second < y.second;
    });
    for (const auto& [v,w] : a) std::cout << v << ':' << w << '\n';
    std::map<int,int> m;
    std::unordered_map<int,int> h;
    ++m[4]; ++h[4];
    std::cout << m.at(4) << ' ' << h.at(4) << '\n';
    std::queue<int> q;
    std::priority_queue<int> big;
    std::priority_queue<int, std::vector<int>, std::greater<int>> small;
    for (int x : {4,1,2}) { q.push(x); big.push(x); small.push(x); }
    while (!q.empty()) {
        std::cout << q.front() << ' ' << big.top() << ' ' << small.top() << '\n';
        q.pop(); big.pop(); small.pop();
    }
}
