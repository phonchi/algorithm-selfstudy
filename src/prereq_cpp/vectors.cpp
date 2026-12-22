#include <iostream>
#include <vector>
void copied(std::vector<int> a) { a[0] = 9; }
void changed(std::vector<int>& a) { a[0] = 9; }
int total(const std::vector<int>& a) {
    return a[0] + a[1];
}
int main() {
    std::vector<int> a{3, 7};
    copied(a);
    std::cout << a[0] << '\n';
    changed(a);
    std::cout << a[0] << '\n';
    std::cout << total(a) << '\n';
}
