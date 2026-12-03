from helpers import *

with open('input1.txt', 'r') as f:
    text = f.read()

freq_map = Counter(lmap(int, text.splitlines()))
by_freq = npa(sorted((freq_map[k], k) for k in freq_map))

# Part 1
print('Part 1:', reduce(op.mul, by_freq[-3:,1]))

# Part 2
print('Part 2:', reduce(op.mul, by_freq[:3,1]))
