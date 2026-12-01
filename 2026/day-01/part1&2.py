N = 1997

from collections import defaultdict

d = defaultdict(int)

for i in range(N):
    temp = int(input())
    d[temp] += 1
    
arr = [[k, v] for k, v in d.items(), reverse=True] # just remove reverse=True and you'll get part 2
arr.sort(key=lambda x: x[1])

prod = arr[0][0] * arr[1][0] * arr[2][0]
print(prod)


