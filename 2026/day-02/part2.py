order = "rvbgyo"

from collections import Counter

s = input()
c = Counter(s)

sorted_str = "".join(sorted(s, key=order.index))

print(sorted_str)

curr = "r"
res = 0

mp = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

for c in sorted_str:
    # print(curr, c, res)
    if mp[curr] > mp[c]:
        res += 6 - (mp[curr] - mp[c])
    elif mp[curr] < mp[c]:
        res += (mp[c] - mp[curr])
    else:
        res += 6
    curr = c
        
print(res)
