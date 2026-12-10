#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Box, Pos

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

G = []
for line in D.splitlines():
    if line:
        G.append([c for c in line])

GB = Box(len(G[0]), len(G))

def print_grid():
    for line in G:
        print(''.join(line))

R = Pos(1, 0)
D = Pos(0, 1)
L = Pos(-1, 0)
U = Pos(0, -1)
dirs = [R, D, L, U]

robots = [p for p in GB.get_positions() if G[p.y][p.x] == '@']
#shelters = set(p for p in G.get_positions() if G[p.y][p.x] == 'S']

special_robot = Pos(17, 15)

def search(r):
    Q = deque([(r + dp, dp, 1) for dp in dirs])
    costs = {}
    min_cost = 1000000000000000000000
    is_found = False
    while len(Q) > 0:
        p, dp, cost = Q.pop()

        if not GB.contains(p):
            continue

        c = G[p.y][p.x]

        if r == special_robot:
            print_grid()
            print("p", p, "dp", dp, "cost", cost, "c", c)

        if (p, dp) in costs:
            if costs[(p, dp)] < cost:
                continue
        costs[(p, dp)] = cost


        if c == 'S': # TODO check "my shelter"
            min_cost = min(cost, min_cost)
            is_found = True
        elif c in "#@":
            continue
        elif c == '.':
            for dpp in dirs:
                Q.append((p + dpp, dpp, cost + 1))
        else:
            print("Didnt think of character: ", c)
            assert False

    if not is_found:
        print("couldnt find shelter for r:", r)
    assert is_found

    return min_cost

print_grid()
for r in robots:
    problem1 += search(r)
    print(problem1)



end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
