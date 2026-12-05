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

values = { 0 }
states = { 0 }

while states:
    for state in list(states):
        for action in actions:
            screen = action[0](state, *action[1:])
            if screen in values:
                pass # we've seen this state before, ignore
            else:
                if screen < 10000:
                    # new state to explore
                    values.add(screen)
                    states.add(screen)
        states.remove(state) # state has been explored
        
print(sum(values))
