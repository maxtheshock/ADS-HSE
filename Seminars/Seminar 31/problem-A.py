import sys
sys.setrecursionlimit(100000)

n, m = map(int, input().split())

adj = [[] for i in range(n+1)]
edges = dict()

for i in range(m):
    v, u = map(lambda x : int(x) - 1, input().split())
    adj[v].append(u)
    adj[u].append(v)
    if v > u:
        v, u = u, v
    edges[(v, u)] = edges[(u, v)] = i

used = [False for i in range(n)]
h_cur = [0 for i in range(n)]
h_min = [0 for i in range(n)]

res = set()

def dfs(v: int, p: int = -1):
    global used
    used[v] = True
    if p == -1:
        p = v
    h_cur[v] = h_min[v] = h_cur[p] + 1
    for to in adj[v]:
        if not used[to]:
            dfs(to, v)
            h_min[v] = min(h_min[v], h_min[to])
            if h_cur[v] < h_min[to]:
                res.add(edges[(v, to)])
        elif to != p:
            h_min[v] = min(h_min[v], h_cur[to])

dfs(1)
print(len(res))
for i in sorted(res):
    print(i+1, end='\n')
