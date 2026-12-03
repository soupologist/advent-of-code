N = 141

grid = []

for i in range(N):
    row = list(input())
    grid.append(row)
    
res = 0

for r in range(N):
    for c in range(N):
        if grid[r][c] == '#':
            
            for w in range(1, N):
                # print (r, c, w)
                if (r + w >= N) or (c + w >= N):
                    continue
                if grid[r + w][c] != "#":
                    continue
                if grid[r][c + w] != "#":
                    continue
                if grid[r + w][c + w] != "#":
                    continue
                res += 1
                # print(r, c, w)
print(res)