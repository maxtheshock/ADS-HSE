#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<int> opt(n+3);
    std::vector<int> a(n+3), b(n+3), c(n+3);

    opt[0] = 1000000000;
    opt[1] = 1000000000;
    opt[2] = 0;

    for (int i = 3; i < n+3; ++i) {
        std::cin >> a[i] >> b[i] >> c[i];
    }

    for (int i = 3; i < n+3; ++i) {
        opt[i] = std::min({opt[i-1]+a[i], opt[i-2]+b[i-1], opt[i-3]+c[i-2]});
    }

    std::cout << opt[n+2] << std::endl;
}
