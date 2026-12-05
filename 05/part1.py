import sys
import itertools

buttons = sys.stdin.read().strip().replace('[', '').replace(']', '').split(' ')

def btn_append(screen, val):
    if screen == 0:
        return val
    return screen * 10 + val

def btn_mul(screen, val):
    return screen * val

def btn_div(screen, val):
    return screen // val

def btn_replace(screen, old, new):
    screen = str(screen)
    screen = screen.replace(str(old), str(new))
    return int(screen)

def btn_oct(screen):
    return int(oct(screen)[2:])

def btn_back(screen):
    return screen // 10

actions = []

for button in buttons:
    if button.isdigit():
        actions.append((btn_append, int(button)))
    elif button[0] == '*':
        actions.append((btn_mul, int(button[1:])))
    elif button[0] == '/':
        actions.append((btn_div, int(button[1:])))
    elif '->' in button:
        left, right = button.split('->')
        actions.append((btn_replace, int(left), int(right)))
    elif button == 'oct':
        actions.append((btn_oct,))
    elif button == 'bksp':
        actions.append((btn_back,))

values = set()

for i in range(3):
    for perm in itertools.product(actions, repeat = i + 1):
        screen = 0
        for action in perm:
            screen = action[0](screen, *action[1:])
        values.add(screen)

print(sum(values))
