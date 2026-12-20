// CLRS 16.1: INCREMENT on a k-bit counter A[0 : k-1], A[0] = lowest bit.
#include <iostream>
#include <vector>
using namespace std;

int increment(vector<int>& A) {      // returns the number of bits flipped
    int k = A.size();
    int i = 0;                       // line 1
    while (i < k && A[i] == 1) {     // line 2
        A[i] = 0;                    // line 3
        i++;                         // line 4
    }
    if (i < k) {                     // line 5
        A[i] = 1;                    // line 6
        return i + 1;
    }
    return i;                        // i == k: all bits reset
}

void bits(const vector<int>& A) {
    for (int j = A.size() - 1; j >= 0; j--) cout << A[j];
}

int main() {
    vector<int> A(8, 0);             // Figure 16.2
    int total = 0;
    for (int n = 0; n <= 16; n++) {
        if (n) total += increment(A);
        cout << (n < 10 ? " " : "") << n << "  ";
        bits(A);
        cout << "  " << total << "\n";
        if (n && total >= 2 * n) { cout << "bound violated\n"; return 1; }
    }
    vector<int> F(8, 1);             // 11111111 -> 00000000
    int c = increment(F);
    bits(F); cout << " after overflow, flips " << c << "\n";
}
