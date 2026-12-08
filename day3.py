from helpers import *

with open('input3.txt', 'r') as f:
    text = f.read()

grid = lmap_nested_npa(lambda c : c =='#', text.splitlines())
trees = np.argwhere(grid)

# Part 1
squares = 0
for x, y in trees:
    n = 1
    while x + n < len(grid[0]) and y + n < len(grid):
        squares += reduce(op.and_, [grid[x,y], grid[x+n,y], grid[x,y+n], grid[x+n,y+n]])
        n += 1

print('Part 1:', squares)

# Part 2
squares = 0
bounds = arr_bounds(grid)
# Tree 1 = (a, b), Tree 2 = (c, d)
# Tree 3 = (a+(d-b), b-(c-a)), Tree 4 = (c+(d-b), d-(c-a))
for (a, b), (c, d) in it.combinations(trees, 2):
    u, v = a+(d-b), b-(c-a)
    x, y = c+(d-b), d-(c-a)
    if (u, v) in bounds and (x, y) in bounds:
        squares += grid[u, v] and grid[x, y]

print('Part 2:', squares / 2) # tree 1-2 and 2-4 will find the same square
