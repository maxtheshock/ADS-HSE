k = int(input())
price = {}
for _ in range(k):
    color, value = input().split()
    price[color] = int(value)

s = input().strip()
n = len(s)

m = int(input())
words = set()
for _ in range(m):
    words.add(input().strip())

prefixes = {""}
for word in words:
    for size in range(1, len(word)+1):
        prefixes.add(word[:size])

clear = [[] for _ in range(n+1)]

for l in range(n-1, -1, -1):
    states = [set() for _ in range(n+1)]
    states[l].add("")

    for r in range(l+1, n+1):
        current = set()
        for prefix in states[r-1]:
            candidate = prefix+s[r-1]
            if candidate in prefixes:
                current.add(candidate)

        for mid in clear[r]:
            current.update(states[mid])

        if not current.isdisjoint(words):
            current.add("")

        if "" in current:
            clear[r].append(l)

        states[r] = current

cost = [0]
for color in s:
    cost.append(cost[-1]+price[color])

best = [0]*(n+1)
for r in range(1, n+1):
    best[r] = best[r-1]

    for l in clear[r]:
        value = best[l]+cost[r]-cost[l]
        if value > best[r]:
            best[r] = value

print(best[n])
