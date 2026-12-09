#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Box, Pos

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

# - # is an obstruction; no traces can pass through this tile.
# - . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# - | is a vertical trace. It connects to the tiles above and below it.
# - - is a horizontal trace. It connects to its left and right.
# - The last four types of tiles are all corner-shaped traces:
#  
#     - F connects to the tile below it and the tile to the right.
#     - 7 connects to the tile below it and the tile to the left.
#     - L connects to the tile above it and the tile to the right.
#     - J connects to the tile above it and the tile to the left.

G = []
for line in D.splitlines():
    if line:
        G.append([c for c in line])

GB = Box(len(G[0]), len(G))
print(GB)

def print_grid():
    for line in G:
        print(''.join(line))

R = Pos(1, 0)
D = Pos(0, 1)
L = Pos(-1, 0)
U = Pos(0, -1)
dirs = [R, D, L, U]
for p in GB.get_positions():
    c = G[p.y][p.x]
    if c == '.':

        # check right
        pr = p + R
        obstructed = False
        if not GB.contains(pr):
           obstructed = True
        else:
           prc = G[pr.y][pr.x]
           if prc == '|' or prc == 'F' or prc == 'L':
               obstructed = True


end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
