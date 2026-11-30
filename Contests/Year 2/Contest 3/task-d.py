n, m = map(int, input().split())

dp = [[False for j in range(m)] for i in range(n)]

for i in range(n-1, -1, -1):
    for j in range(m-1, -1, -1):
        dominating = False
        for _i in range(i+1, n):
            if dp[_i][j] == False:
                dominating = True
                break
        for _j in range(j+1, m):
            if dp[i][_j] == False:
                dominating = True
                break
        k = 1
        while (i+k < n and j+k < m):
            if dp[i+k][j+k] == False:
                dominating = True
                break
            k += 1
        dp[i][j] = dominating

if dp[0][0] == True:
    print("1")
else:
    print("2")
