from helpers import *

with open('input1.txt', 'r') as f:
    text = f.read()

ids = lmap(int, text.splitlines())

# Part 1
freq_map = defaultdict(int)
for id in ids:
    freq_map[id] += 1

by_freq = npa(sorted((freq_map[k], k) for k in freq_map))

print('Part 1:', reduce(op.mul, by_freq[-3:,1]))

# Part 2
print('Part 2:', reduce(op.mul, by_freq[:3,1]))
