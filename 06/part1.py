import sys
from collections import defaultdict

adjlist = defaultdict(list)

for line in sys.stdin.readlines():
    light1, others = line.strip().split('-')
    for l in others.split(','):
        adjlist[light1].append(l)
        adjlist[l].append(light1)

corners = [i[0] for i in adjlist.items() if len(i[1]) == 2]

grid = []

top = []

current = corners[0]
corners.remove(current)

found_corner = False
while not found_corner:
    top.append(current)

    for next in adjlist[current]:
        if len(adjlist[next]) == 3:
            # prevent going back to where we came from
            adjlist[next].remove(current)
            # remove this so we know what is still left to do
            adjlist[current].remove(next)
            current = next
            break
        if next in corners:
            found_corner = True
            top.append(next)
            corners.remove(next)
            adjlist[next].remove(current)
            adjlist[current].remove(next)
            break

grid.append(top)

while grid[-1][0] not in corners:
    prev_row = grid[-1]
    row = []

    for above_light in prev_row:
        # There should be a single neighbour by this point
        assert len(adjlist[above_light]) == 1
        this_light = adjlist[above_light].pop()
        adjlist[this_light].remove(above_light)
        if row:
            # Remove connections on the row, leaving only below ones left
            adjlist[this_light].remove(row[-1])
            adjlist[row[-1]].remove(this_light)
        row.append(this_light)

    grid.append(row)

# Must be odd number to have a middle
assert len(grid) % 2 == 1
middle_row = grid[len(grid) // 2]
assert len(middle_row) % 2 == 1

print(middle_row[len(middle_row) // 2])
