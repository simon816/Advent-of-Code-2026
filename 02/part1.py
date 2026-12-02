import sys

instructions = list(sys.stdin.readline().strip())

order = list('roygbv')

position = 'r'

moves = 0

for i in instructions:
    cur_index = order.index(position)
    new_index = order.index(i)
    if new_index <= cur_index:
        new_index += 6
    move = new_index - cur_index
    moves += move
    position = i

print(moves)
