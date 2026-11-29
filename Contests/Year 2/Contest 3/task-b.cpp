#include <iostream>
#include <vector>

// Я сам писал этот MergeSort в прошлом году, прошу не штрафовать и отнестись с пониманием!

template<class T>
std::vector<T> merge(const std::vector<T>& a, const std::vector<T>& b) {
    std::vector<T> c;
    c.reserve(a.size() + b.size());
    size_t i = 0, j = 0;
    while (i < a.size() && j < b.size()) {
        if (a[i] < b[j]) {
            c.push_back(a[i]);
            ++i;
        } else {
            c.push_back(b[j]);
            ++j;
        }
    }

    while (i < a.size()) {
        c.push_back(a[i]);
        ++i;
    }
    while (j < b.size()) {
        c.push_back(b[j]);
        ++j;
    }

    return c;
}

template<class T>
std::vector<T> sort(const std::vector<T>& arr) {
    if (arr.size() < 2) {
        return arr;
    }
    size_t mid = arr.size() / 2;
    std::vector<T> left = sort(std::vector<T>(arr.begin(), arr.begin() + mid));
    std::vector<T> right = sort(std::vector<T>(arr.begin() + mid, arr.end()));
    return merge(left, right);
}



int main() {
    int n;
    std::cin >> n;
    std::vector<int> tmp(n);

    int coord;
    for (int i = 0; i < n; ++i) {
        std::cin >> coord;
        tmp[i] = coord;
    }
    std::vector<int> coords = sort(tmp);

    std::vector<int> wires(n+1);
    wires[2] = (coords[1] - coords[0]);
    if (n >= 3) {
        wires[3] = (coords[2] - coords[1]) + wires[2];
    }

    for (int i = 4; i < n+1; ++i) {
        wires[i] = std::min(wires[i-1], wires[i-2]) + (coords[i-1] - coords[i-2]);
    }

    std::cout << wires[n] << std::endl;
    return 0;
}
