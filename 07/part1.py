import sys

knowns = {}
unknowns = {}

for line in sys.stdin.readlines():
    name, desc = line.strip().split(' is ')
    if desc.startswith('at'):
        pos = tuple(map(int, desc[3:].split(',')))
        knowns[name] = pos
    elif desc.startswith('between'):
        p1, p2 = desc[8:].split(' and ')
        unknowns[name] = ('between', p1, p2)
    else:
        loc, ref = desc.split(' from ')
        rel = tuple(map(int, loc.replace('+', '').split(',')))
        unknowns[name] = ('relative', rel, ref)

while 'SHOVEL' in unknowns:
    for name, (type, *args) in list(unknowns.items()):
        if type == 'between':
            p1, p2 = args
            if p1 in knowns and p2 in knowns:
                loc1, loc2 = knowns[p1], knowns[p2]
                dx = (loc2[0] - loc1[0]) // 2
                dy = (loc2[1] - loc1[1]) // 2
                knowns[name] = (loc1[0] + dx, loc1[1] + dy)
                del unknowns[name]
        elif type == 'relative':
            rel, ref = args
            if ref in knowns:
                loc = knowns[ref]
                loc = (loc[0] + rel[0], loc[1] + rel[1])
                knowns[name] = loc
                del unknowns[name]

print(','.join(map(str, knowns['SHOVEL'])))
