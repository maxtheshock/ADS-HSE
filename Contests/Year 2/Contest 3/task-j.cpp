#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;

    std::vector<int> coins(n);
    for (int i = 0; i < n; ++i) {
        std::cin >> coins[i];
    }

    int s;
    std::cin >> s;

    std::vector<int> dp(s+1, 1e9);
    std::vector<int> parent(s+1, -1);

    dp[0] = 0;

    for (int i = 1; i <= s; ++i) {
        for (int j : coins) {
            if (i >= j && dp[i-j] + 1 < dp[i]) {
                dp[i] = dp[i-j] + 1;
                parent[i] = j;
            }
        }
    }

    if (dp[s] == 1e9) {
        std::cout << -1 << std::endl;
    } else {
        std::cout << dp[s] << std::endl;
        int curr = s;
        while (curr > 0) {
            std::cout << parent[curr] << ' ';
            curr -= parent[curr];
        }
        std::cout << std::endl;
    }

    return 0;
}
