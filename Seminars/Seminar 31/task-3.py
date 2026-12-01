n, m = map(int, input().split())

dp = [[0 for j in range(m)] for i in range(n)]
for i in range(n):
    s = input()
    aux = s.split()
    for j in range(m):
        dp[i][j] = int(aux[j])

res = [[0 for j in range(m)] for i in range(n)]

res[0][0] = dp[0][0]
for i in range(1, n):
    if (dp[i][0] != -1):
        res[i][0] = dp[i][0] + res[i-1][0]
    elif (dp[i][0] == -1):
        res[i][0] = -1
    elif (dp[i][0] == -1):
            res[i][0] = -1

for j in range(1, m):
    if (dp[0][j] != -1):
        res[0][j] = dp[0][j] + res[0][j-1]
    elif (dp[0][j-1] == -1):
        res[0][j] = dp[0][j]
    else:
        res[0][j] = -1

for i in range(1, n):
    for j in range(1, m):
        if (dp[i][j] == -1):
            res[i][j] = -1
        if (dp[i-1][j] != -1 and dp[i][j-1] != -1):
            res[i][j] = min(res[i-1][j], res[i][j-1]) + dp[i][j]
        elif (dp[i-1][j] == -1 and dp[i][j-1] != -1):
            res[i][j] = res[i][j-1] + dp[i][j]
        elif (dp[i-1][j] != -1 and dp[i][j-1] == -1):
            res[i][j] = res[i-1][j] + dp[i][j]
        else:
            res[i][j] = -1

print(res[n-1][m-1])

print(res)