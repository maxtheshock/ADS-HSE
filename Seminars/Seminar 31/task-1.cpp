#include <iostream>
#include <vector>
#include <cstdint>

int main() {
    int64_t n, k; // n - кол-во рейсов, k - время на уборку полосы
    std::cin >> n >> k;

    std::vector<int64_t> t(n);
    std::vector<int64_t> a;
    for (int64_t i = 0; i < n; ++i) {
        std::cin >> t[i];
    }

    a.push_back(t[0]);
    for (int64_t i = 1; i < n; ++i) {
        if (t[i]-a[i-1] < k) {
            a.push_back(a[i-1]+k);
        } else {
            a.push_back(t[i]);
        }
    }

    for (int64_t i = 0; i < n; ++i) {
        std::cout << a[i] << " ";
    }
    std::cout << std::endl;
    return 0;
}
