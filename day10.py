#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Box, Pos

D_input = sys.stdin.read()

start = time.time()

problem1 = 1
problem2 = 0

R = Pos(1, 0)
D = Pos(0, 1)
L = Pos(-1, 0)
U = Pos(0, -1)
dirs = [R, D, L, U]

for region in D_input.split('\n\n'):

    G = []
    x_max = 0
    y_max = 0
    for line in region.splitlines():
        if line:
            G.append([c for c in line])
            x_max = max(len(line), x_max)
            y_max += 1

    for y in range(y_max):
        line = G[y]
        if len(line) < x_max:
            line = line + ['.'] * (x_max - len(line))
        G[y] = line


    GB = Box(x_max, len(G))

    def print_grid(p=None):
        if not p:
            for line in G:
                print(''.join(line))
        else:
            for y, line in enumerate(G):
                to_print = []
                for x, c in enumerate(line):
                    if p == Pos(x, y):
                        to_print.append('R')
                    else:
                        to_print.append(c)
                print(''.join(to_print))




    robots = [p for p in GB.get_positions() if G[p.y][p.x] == '@']
    #shelters = set(p for p in G.get_positions() if G[p.y][p.x] == 'S']

    special_robot = Pos(17, 15)

    def search(r):
        Q = deque([(r + dp, dp, 1) for dp in dirs if GB.contains(r + dp)])
        is_trace_robot = (r == special_robot)
        costs = {}
        min_cost = 1000000000000000000000
        is_found = False
        while len(Q) > 0:
            p, dp, cost = Q.pop()
            assert GB.contains(p)
            c = G[p.y][p.x]

            if is_trace_robot:
                print_grid(p)
                print("p", p, "dp", dp, "cost", cost, "c", c, "found cost?", (p, dp) in costs)

            if c in "#@":
                continue

            if (p, dp) in costs:
                if costs[(p, dp)] < cost:
                    continue
            costs[(p, dp)] = cost


            if c == 'S': # TODO check "my shelter"
                min_cost = min(cost, min_cost)
                is_found = True
            elif c == '.':
                if is_trace_robot:
                    print("this", (c, p, dp, cost), dirs)
                for dpp in dirs:
                    np = p + dpp
                    if not GB.contains(np):
                        continue

                    next = (np, dpp, cost + 1)
                    if is_trace_robot:
                        print("next:", next)
                    Q.append(next)
            else:
                print("Didnt think of character: ", c)
                assert False

        if not is_found:
            print("couldnt find shelter for r:", r)
        assert is_found

        return min_cost

    region_sum = 0
    for r in robots:
        region_sum += search(r)
        print(region_sum)

    problem1 *= region_sum


end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
