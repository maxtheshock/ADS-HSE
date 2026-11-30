#include <iostream>
#include <vector>

int main() {
    int n, m;
    std::cin >> n >> m;

    std::vector<int> a(n);
    std::vector<int> b(m);
    for (int i = 0; i < n; ++i) {
        std::cin >> a[i];
    } for (int j = 0; j < m; ++j) {
        std::cin >> b[j];
    }
    std::vector<int> dp(m, 0);

    for (int i = 0; i < n; ++i) {
        int best = 0;
        int cur_a = a[i];
        for (int j = 0; j < m; ++j) {
            if (cur_a == b[j]) {
                if (best + 1 > dp[j]) {
                    dp[j] = best + 1;
                }
            }
            else if (b[j] < cur_a) {
                if (dp[j] > best) {
                    best = dp[j];
                }
            }
            
        }
    }

    int res = 0;
    for (int x : dp) {
        if (x > res) { res = x; };
    }
    std::cout << res << std::endl;
    return 0;
}
