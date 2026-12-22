#include <iostream>
#include <functional>
int main() {
    int calls = 0;
    std::function<int(int)> sum;
    sum = [&](int n) -> int {
        ++calls;
        if (n == 0) return 0;
        return n + sum(n - 1);
    };
    std::cout << sum(3) << '\n';
    std::cout << calls << '\n';
}
