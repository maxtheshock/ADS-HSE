def lev_dist(_s1, _s2):
    _n = len(_s1)
    _m = len(_s2)

    dp = [[_i+_j for _j in range(_m+1)] for _i in range(_n+1)]
    for _i in range(1, _n+1):
        for _j in range(1, _m+1):
            if _s1[_i-1] == _s2[_j-1]:
                dp[_i][_j] = dp[_i-1][_j-1]
            else:
                dp[_i][_j] = min(dp[_i-1][_j-1], dp[_i-1][_j], dp[_i][_j-1]) + 1
            if _i > 1 and _j > 1 and _s1[_i - 1] == _s2[_j - 2] and _s1[_i - 2] == _s2[_j - 1]:
                dp[_i][_j] = min(dp[_i][_j], dp[_i - 2][_j - 2] + 1)


    return dp[_n][_m]


n = int(input())
results = []

for i in range(n):
    s1 = input().strip()
    s2 = input().strip()

    d = lev_dist(s1, s2)
    results.append(d)

print(*results)
