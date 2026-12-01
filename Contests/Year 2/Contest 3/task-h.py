import sys

def main():
    s = sys.stdin.readline().strip()
    n = len(s)
    dp = [[0]*n for _ in range(n)]

    for l in range(n-1, -1, -1):
        dp[l][l] = 1
        if l == n-1:
            continue

        cur = dp[l]
        following = dp[l+1]
        for r in range(l+1, n):
            if s[l] == s[r]:
                cur[r] = following[r-1]+2
            else:
                cur[r] = following[r]
                if cur[r-1] > cur[r]:
                    cur[r] = cur[r-1]

    half = []
    l, r = 0, n-1

    while l < r:
        if (s[l] == s[r]):
            half.append(s[l])
            l += 1
            r -= 1
        elif (dp[l][r-1] > dp[l+1][r]):
            r -= 1
        else:
            l += 1

    mid = s[l] if l == r else ""
    pref = ''.join(half)
    res = pref+mid+pref[::-1]

    print(dp[0][n-1])
    print(res)

main()
