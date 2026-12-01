n = int(input())
a = []
while len(a) < n:
    a.extend(map(int, input().split()))

buckets = []

for x in a:
    l, r = 0, len(buckets)
    while l < r:
        mid = (l+r) // 2
        if buckets[mid] < x:
            l = mid+1
        else:
            r = mid
    
    if l == len(buckets):
        buckets.append(x)
    else:
        buckets[l] = x

print(n-len(buckets))
