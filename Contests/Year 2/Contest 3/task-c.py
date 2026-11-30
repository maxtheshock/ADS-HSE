n, m = map(int, input().split())

dp = [[-1 for j in range(m)] for i in range(n)]
dp[0][0] = 1

steps = [(1,-2), (-1,-2), (-2,-1), (-2,1)]

def move(i, j):
    if i < 0 or j < 0 or i >= n or j >= m:
        return 0
    if dp[i][j] != -1:
        return dp[i][j]

    dp[i][j] = 0
    for _i, _j in steps:
        dp[i][j] += move(i+_i, j+_j)
    return dp[i][j]

print(move(n-1, m-1))
