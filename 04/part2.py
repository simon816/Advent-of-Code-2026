import sys

barcode = sys.stdin.read().replace("\n", "")

for size in range(1, len(barcode) + 1):
    candidate = list(barcode[:size])
    if candidate.count('?') == len(candidate):
        continue

    matched = True
    for offset in range(0, len(barcode), size):
        slice = barcode[offset:offset+size]
        for i in range(len(slice)):
            pattern = candidate[i]
            check = slice[i]
            if check == '?':
                continue
            # first to claim the ?
            if pattern == '?':
                candidate[i] = check
            elif pattern != check:
                matched = False
                break
        if not matched:
            break
    if matched:
        print(size)
        break
