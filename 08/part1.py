import sys

seed = start = length = None

for line in sys.stdin.readlines():
    key, value = line.strip().split(': ')
    if key == 'Seed':
        seed = value
    elif key == 'Password start':
        start = int(value)
    elif key == 'Password length':
        length = int(value)

string = seed

n = 0
while len(string) < start + length:
    string += string[n:n+n+1][::-1]
    n += 1 

idx = start - 1

print(string[idx:idx+length])
