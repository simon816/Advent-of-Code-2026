import sys
from collections import Counter

instructions = list(sys.stdin.readline().strip())

order = list('roygbv')

distance_to = {}
for i, w in enumerate(order):
    for j, other in enumerate(order):
        if j < i:
            j += 6
        dist = j - i
        if dist == 0:
            dist = 6
        distance_to[w + other] = dist

remaining = Counter(instructions)

dist = 0
last = 'r'
if 'r' in remaining:
    dist += remaining['r'] * 6
if 'v' in remaining:
    dist += distance_to[last + 'v']
    dist += (remaining['v'] - 1) * 6
    last = 'v'
if 'b' in remaining:
    dist += distance_to[last + 'b']
    dist += (remaining['b'] - 1) * 6
    last = 'b'
if 'g' in remaining:
    dist += distance_to[last + 'g']
    dist += (remaining['g'] - 1) * 6
    last = 'g'
if 'y' in remaining:
    dist += distance_to[last + 'y']
    dist += (remaining['y'] - 1) * 6
    last = 'y'
if 'o' in remaining:
    dist += distance_to[last + 'o']
    dist += (remaining['o'] - 1) * 6

print(dist)
