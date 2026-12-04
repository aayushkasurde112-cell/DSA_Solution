#include <bits/stdc++.h>
using namespace std;

int main() {
    string N;
    cin >> N; // Read as a string to handle up to 100,000 digits

    int freq[10] = {0};

    for (char c : N) {
        freq[c - '0']++; // Convert char '0'-'9' to index 0-9
    }

    for (int i = 0; i < 10; i++) {
        cout << freq[i] << " ";
    }
    cout << "\n";

    return 0;
}
