mp = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

s = input()

curr = "r"
res = 0

for c in s:
    # print(curr, c, res)
    if mp[curr] > mp[c]:
        res += 6 - (mp[curr] - mp[c])
    elif mp[curr] < mp[c]:
        res += (mp[c] - mp[curr])
    else:
        res += 6
    curr = c
        
print(res)
