import sys

barcodes = []
for line in sys.stdin.readlines():
    barcodes.append(line.strip())

colours = 'roygbv'

cost = 0

for code in barcodes:

    if code.count('?') >= len(code) - 1:
        cost += 1
        continue

    branches = []
    for c in colours:
        branches.append([c])

    pos = 0

    print(code)
    while pos < len(code):
        new_branches = []
        for branch in list(branches):

            maybe = branch[pos]
            val = code[pos]
            if val == maybe:
                if pos == len(code) - 1:
                    new_branches.append(branch)
                else:
                    for c in colours:
                        new_branches.append(branch + [c])
            elif val == '?':
                if pos == len(code) - 1:
                    new_branches.append(branch)
                else:
                    for c in colours:
                        new_branches.append(branch + [c])
            else:
                pass
        branches = new_branches
        pos += 1

    smallest = 99999
    smallest_seq = []
    for branch in branches:

        for i in range(len(branch)):
            seq = branch[:i + 1]
            repeat = int(len(branch) / len(seq)) + 1
            if (seq * repeat)[:len(branch)] == branch and len(seq) < smallest:
                smallest = len(seq)
                smallest_seq = seq
                if smallest == 1:
                    break
        if smallest == 1:
            break
    print(smallest_seq)
    cost += smallest

print(cost)
