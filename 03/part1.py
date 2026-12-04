import sys

grid = []
for line in sys.stdin.readlines():
    grid.append(line.strip())

count = 0
for y, row in enumerate(grid):
    for x, cell in enumerate(row):
        if cell == '#':
            for size in range(1, len(row) - y):
                if x + size >= len(row):
                    break
                a = row[x + size]
                b = grid[y + size][x]
                c = grid[y + size][x + size]
                if a + b + c == '###':
                    count += 1

print(count)
