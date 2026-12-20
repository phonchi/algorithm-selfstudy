// CLRS 16.3: potential method for the binary counter, Phi = number of 1s.
#include <iostream>
#include <vector>
using namespace std;

int increment(vector<int>& A) {
    int k = A.size(), i = 0;
    while (i < k && A[i] == 1) { A[i] = 0; i++; }
    if (i < k) { A[i] = 1; return i + 1; }
    return i;
}
int ones(const vector<int>& A) { int b = 0; for (int x : A) b += x; return b; }

int main() {
    for (int start : {0b00000000, 0b10110111, 0b11111010}) {
        vector<int> A(8);
        for (int j = 0; j < 8; j++) A[j] = (start >> j) & 1;
        int b0 = ones(A), total = 0, n = 16;
        for (int i = 1; i <= n; i++) {
            int before = ones(A), c = increment(A);
            int chat = c + ones(A) - before;          // (16.2)
            if (chat > 2) { cout << "c_hat > 2\n"; return 1; }
            total += c;
        }
        int bn = ones(A);
        cout << "start " << start << ": sum c = " << total << ", 2n - bn + b0 = "
             << 2 * n - bn + b0 << "\n";
    }
}
