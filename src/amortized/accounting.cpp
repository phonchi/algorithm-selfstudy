// CLRS 16.2: accounting method; credit = total charge - total actual cost.
#include <iostream>
#include <vector>
using namespace std;

int increment(vector<int>& A) {
    int k = A.size(), i = 0;
    while (i < k && A[i] == 1) { A[i] = 0; i++; }
    if (i < k) { A[i] = 1; return i + 1; }
    return i;
}

int main() {
    // Stack: PUSH charged 2, MULTIPOP charged 0
    vector<int> S;
    int credit = 0;
    for (int n = 1; n <= 12; n++) {
        int cost, charge;
        if (n % 4) { S.push_back(n); cost = 1; charge = 2; }
        else {
            cost = 0;
            for (int k = 5; !S.empty() && k > 0; k--) { S.pop_back(); cost++; }
            charge = 0;
        }
        credit += charge - cost;
        if (credit != (int)S.size()) { cout << "mismatch\n"; return 1; }
        cout << "n = " << n << (n % 4 ? "  PUSH        " : "  MULTIPOP(5) ")
             << "cost " << cost << "  credit " << credit << "\n";
    }
    // Counter: charge 2 when a bit is set to 1
    vector<int> A(4, 0);
    credit = 0;
    for (int n = 1; n <= 16; n++) {
        int cost = increment(A), ones = 0;
        for (int b : A) ones += b;
        credit += (ones ? 2 : 0) - cost;
        if (credit != ones || credit < 0) { cout << "mismatch\n"; return 1; }
    }
    cout << "credit after 16 increments of a 4-bit counter: " << credit << "\n";
}
