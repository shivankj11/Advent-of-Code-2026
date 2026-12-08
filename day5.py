from helpers import *

with open('input5.txt', 'r') as f:
    text = f.read()

buttons = lmap(lambda s : s[1:-1], text.split())

def apply(x : int, button : str) -> int:
    match button:
        case "bksp":
            result = x // 10
        case "oct":
            result = int(np.base_repr(x, base=8))
        case _ if len(button) == 1:
            result = x * 10 + int(button)
        case _ if button.startswith("*"):
            n = int(button[1])
            result = x * n 
        case _ if button.startswith("/"):
            n = int(button[1])
            result = x // int(n)
        case _:
            s = str(x).replace(*button.split('->'))
            result = int(s)
    return x if result >= 1e4 else result

# Part 1
reachable = {0}
for bs in it.product(buttons, repeat=3):
    reachable = reachable.union(it.accumulate(bs, apply, initial=0))

print('Part 1:', sum(reachable))

# Part 2
curr, new = set(), reachable
while len(new) != len(curr):
    curr = new
    new = {apply(x, button) for button in buttons for x in curr}

print('Part 2:', sum(curr))
