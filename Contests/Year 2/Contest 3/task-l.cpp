#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;

    std::vector<int> w(n);
    int total = 0;
    for (int i = 0; i < n; ++i) {
        std::cin >> w[i];
        total += w[i];
    }

    int half = total / 2;
    std::vector<bool> dp(half+1, false);
    dp[0] = true;

    for (int weight : w) {
        for (int j = half; j >= weight; --j) {
            if (dp[j-weight]) { dp[j] = true; }
        }
    }

    for (int s = half; s >= 0; --s) {
        if (dp[s]) {
            std::cout << total - 2*s << std::endl;
            break;
        }
    }
    return 0;
}
