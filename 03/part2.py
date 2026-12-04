import sys

grid = []
for line in sys.stdin.readlines():
    grid.append(line.strip())

count = 0
for y, row in enumerate(grid):
    for x, cell in enumerate(row):
        if cell == '#':
            for size in range(1, (len(row) - y) + len(grid)):
                for rotation in range(size):
                    l1 = size - rotation
                    l2 = rotation
                    p1 = (y + l2, x + l1)
                    p2 = (p1[0] + l1, p1[1] - l2)
                    p3 = (p2[0] - l2, p2[1] - l1)
                    if p1[0] >= len(grid) or p2[0] >= len(grid) or p3[0] < 0:
                        continue
                    if p1[1] >= len(row) or p2[1] < 0 or p3[1] < 0:
                        continue

                    a = grid[p1[0]][p1[1]]
                    b = grid[p2[0]][p2[1]]
                    c = grid[p3[0]][p3[1]]
                    if a + b + c == '###':
                        count += 1

print(count)
