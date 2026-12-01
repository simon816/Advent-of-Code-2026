import sys
from collections import Counter

c = Counter()
for line in sys.stdin.readlines():
    c.update({ int(line.strip()): 1 })

l = list(c.most_common())

print(l[-1][0] * l[-2][0] * l[-3][0])

