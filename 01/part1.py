import sys
from collections import Counter

c = Counter()
for line in sys.stdin.readlines():
    c.update({ int(line.strip()): 1 })

n = 1
for e in c.most_common(3):
    n *= e[0]
print(n)


