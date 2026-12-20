#include <iostream>
#include <iomanip>
#include <vector>
#include <string>
#include <limits>
using namespace std;
const double INF = numeric_limits<double>::infinity();
using Matrix = vector<vector<double>>;
using Pred = vector<vector<int>>;                 // 0 stands for NIL

string fmt(double x) { return x == INF ? "inf" : to_string((long long)x); }

// FLOYD-WARSHALL with the predecessor matrix of (23.7)-(23.8); prints D^(0) and D^(n)
void floydWarshall(Matrix D, Matrix& out, Pred& P, bool show) {
    int n = D.size();
    P.assign(n, vector<int>(n, 0));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            if (i != j && D[i][j] != INF) P[i][j] = i + 1;
    for (int k = 0; k <= n; k++) {
        if (k > 0) {
            Matrix nd = D; Pred np = P;           // new matrices D^(k), Pi^(k)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (D[i][k - 1] + D[k - 1][j] < D[i][j]) {
                        nd[i][j] = D[i][k - 1] + D[k - 1][j];
                        np[i][j] = P[k - 1][j];
                    }
            D = nd; P = np;
        }
        if (!show || (k > 0 && k < n)) continue;     // D^(0) and D^(n) only
        cout << "D^" << k << "                  Pi^" << k << "\n";
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) cout << setw(4) << fmt(D[i][j]);
            cout << "    ";
            for (int j = 0; j < n; j++) cout << setw(4) << (P[i][j] ? to_string(P[i][j]) : "NIL");
            cout << "\n";
        }
    }
    out = D;
}

void printPath(const Pred& P, int i, int j) {     // PRINT-ALL-PAIRS-SHORTEST-PATH
    if (i == j) cout << i << " ";
    else if (P[i - 1][j - 1] == 0) cout << "no path from " << i << " to " << j << " exists ";
    else { printPath(P, i, P[i - 1][j - 1]); cout << j << " "; }
}

int main() {
    Matrix W{{0, 3, 8, INF, -4}, {INF, 0, INF, 1, 7}, {INF, 4, 0, INF, INF},
             {2, INF, -5, 0, INF}, {INF, INF, INF, 6, 0}};   // Figure 23.1
    Matrix D; Pred P;
    floydWarshall(W, D, P, true);
    printPath(P, 1, 3); cout << " weight " << fmt(D[0][2]) << "\n";
    Matrix N{{0, 1, INF}, {INF, 0, -3}, {1, INF, 0}};         // negative cycle
    floydWarshall(N, D, P, false);
    cout << "Diagonal:";
    for (int i = 0; i < 3; i++) cout << " " << fmt(D[i][i]);
    cout << "\n";
}
