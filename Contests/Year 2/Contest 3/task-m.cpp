#include <iostream>
#include <vector>

int main() {
    long mod = 998244353;
    int N, S;
    std::cin >> N >> S;

    std::vector<int> dp(S+1, 0);
    int res = 0;

    for (int r = 1; r <= N; ++r) {
        int a;
        std::cin >> a;

        ++dp[0];
        if (dp[0] == mod) { dp[0] = 0; }
        for (int s = S; s >= a; --s) {
            dp[s] += dp[s-a];
            if (dp[s] >= mod) { dp[s] -= mod; }
        }

        res += dp[S];
        if (res >= mod) { res -= mod; }
    }

    std::cout << res << std::endl;
    return 0;
}
