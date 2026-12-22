#include <iostream>
#include <vector>
int main() {
    const std::vector<int> empty;
    const std::vector<int> a{3, 7};
    // Both sizes are representable as int.
    std::cout << static_cast<int>(empty.size()) - 1 << '\n';
    for (int i = static_cast<int>(a.size()) - 1; i >= 0; --i) {
        std::cout << a[i] << '\n';
    }
}
