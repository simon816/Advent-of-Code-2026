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

def get_positions():
    pos1 = pos2 = pos3 = None
    for i, r in enumerate(grid):
        y = len(grid) - i - 1
        if '1' in r:
            pos1 = r.index('1'), y, '1'
        if '2' in r:
            pos2 = r.index('2'), y, '2'
        if '3' in r:
            pos3 = r.index('3'), y, '3'

    return (pos1, pos2, pos3)

"""

 1 2 3
 4 5 6

 3 6
 2 5
 1 4

"""

def rotate():
    global grid
    old_width = len(grid[0])
    new_grid = [[] for _ in range(old_width)]

    for row in grid:
        for idx, value in enumerate(row):
            new_height = old_width - idx - 1
            new_grid[new_height].append(value)

    grid = new_grid

# Didn't need these lol
def flip_x():
    raise NotImplementedError()

def flip_y():
    raise NotImplementedError()

# desired x order: 2, 1, 3
# desired y order: 1, 3, 2
# regardless of flips and rotates, 3 will always be middle y and 1 will always be middle x

positions = get_positions()
xorder = sorted(positions, key = lambda p: p[0])

if xorder[1][2] == '1':
    pass # x is on the right axis
elif xorder[1][2] == '3':
    # x is actually the y axis
    rotate()
else:
    assert False, 'something went wrong'

# Now we know x and y are oriented correctly, check for flips

positions = get_positions()
xorder = sorted(positions, key = lambda p: p[0])
yorder = sorted(positions, key = lambda p: p[1])

if xorder[0][2] == '2':
    pass # correct order
elif xorder[0][2] == '3':
    flip_x()
else:
    assert False, 'something went wrong'

if yorder[0][2] == '1':
    pass # correct order
elif yorder[0][2] == '2':
    flip_y()
else:
    assert False, 'something went wrong'

positions = get_positions()
pos1 = positions[0]
shift_x = 47 - pos1[0]
shift_y = 30 - pos1[1]

for i, r in enumerate(grid):
    y = len(grid) - i - 1
    for x, val in enumerate(r):
        if val == '2026':
            print('%d,%d' % (x + shift_x, y + shift_y))
