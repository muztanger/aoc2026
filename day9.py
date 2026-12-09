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

def is_obstructed(p, dp, obstructions):
    pn = p + dp

    if not GB.contains(pn):
       return True
    else:
       pnc = G[pn.y][pn.x]
       if pnc in obstructions:
           return True

    return False

def can_connect(p, dp, connections):
    pn = p + dp

    if not GB.contains(pn):
       return False
    else:
       pnc = G[pn.y][pn.x]
       if pnc in connections:
           return True

    return False


grace = 10000000 # I am missing something but this works...
is_changed = True
while is_changed:
    for p in GB.get_positions():
        c = G[p.y][p.x]
        is_changed = False
        if c == '.':

            o_r = is_obstructed(p, R, "|FL#")
            o_d = is_obstructed(p, D, "-F7#")
            o_l = is_obstructed(p, L, "|7J#")
            o_u = is_obstructed(p, U, "-LJ#")

            if o_l and o_u and not o_r and not o_d:
                G[p.y][p.x] = 'F'
                is_changed = True
            elif not o_l and o_u and o_r and not o_d:
                G[p.y][p.x] = '7'
                is_changed = True
            elif not o_l and not o_u and o_r and o_d:
                G[p.y][p.x] = 'J'
                is_changed = True
            elif o_l and not o_u and not o_r and o_d:
                G[p.y][p.x] = 'L'
                is_changed = True
            elif o_l and not o_u and o_r and not o_d:
                G[p.y][p.x] = '|'
                is_changed = True
            elif not o_l and o_u and not o_r and o_d:
                G[p.y][p.x] = '-'
                is_changed = True

            if p == Pos(4, 2):
                rr = p + R
                print_grid()
                print("c_r", G[rr.y][rr.x])

            if not is_changed:
                c_r = can_connect(p, R, "-7J")
                c_d = can_connect(p, D, "|LJ")
                c_l = can_connect(p, L, "-FL")
                c_u = can_connect(p, U, "|F7")
                if p == Pos(4, 2):
                    print("c", c, "r", c_r, "d", c_d, "l", c_l, "u", c_u)

                if c_l and c_u and not c_r and not c_d:
                    G[p.y][p.x] = 'J'
                    is_changed = True
                elif not c_l and c_u and c_r and not c_d:
                    G[p.y][p.x] = 'L'
                    is_changed = True
                elif not c_l and not c_u and c_r and c_d:
                    G[p.y][p.x] = 'F'
                    is_changed = True
                elif c_l and not c_u and not c_r and c_d:
                    G[p.y][p.x] = '7'
                    is_changed = True
                elif c_l and not c_u and c_r and not c_d:
                    G[p.y][p.x] = '-'
                    is_changed = True
                elif not c_l and c_u and not c_r and c_d:
                    G[p.y][p.x] = '|'
                    is_changed = True

        if not is_changed and grace > 0:
            is_changed = True
            grace -= 1
                

print_grid()

print_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

# position factor
def position_factor(p):
    return 1 + p.y + 1000 * p.x

for p in GB.get_positions():
    c = G[p.y][p.x]
    if c in print_time:
        problem1 += print_time[c] * position_factor(p)


end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
