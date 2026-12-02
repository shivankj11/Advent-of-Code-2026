from helpers import *

with open('input2.txt', 'r') as f:
    text = f.read()

waypoints = 'roygbv'

# Part 1
program = 'r' + text
positions = dict(zip(waypoints, range(len(waypoints))))
get_dist = lambda pair : (positions[pair[1]] - positions[pair[0]]) % len(waypoints) or len(waypoints)

print('Part 1:', sum(get_dist(pair) for pair in it.pairwise(program)))

# Part 2
program = Counter(text)
curr, dist = 'r', 0
while program:
    dist_options = {option : get_dist((curr, option)) for option in program}
    best, best_dist = max(dist_options.items(), key=lambda c : c[1])
    dist += best_dist
    program[best] -= 1
    if not program[best]: del program[best]
    curr = best

print('Part 2:', dist)
