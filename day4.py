from helpers import *

with open('input4.txt', 'r') as f:
    text = f.read()

instructions = text.splitlines()

# Part 1
def pieces_work(word, n):
    for i in range(0, n):
        ss = word[i::n]
        if len(set(ss).difference({'?'})) > 1:
            return False
    return True

total = 0
for word in instructions:
    for n in range(1, len(word)+1):
        if pieces_work(word, n):
            total += n
            break

print('Part 1:', total)

# Part 2
total = 0
word = ("").join(instructions)
for n in range(1, len(word)+1):
    if pieces_work(word, n):
        total += n
        break

print('Part 2:', total)
