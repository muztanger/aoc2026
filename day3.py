#!/usr/bin/env pypy3
import math
import sys
import time
from collections import defaultdict, Counter
from operator import attrgetter
from common.positions import Pos
D = sys.stdin.read()
problem1 = 0
problem2 = 0

start = time.time()

T = set()
y = 0
for line in D.splitlines():
    if not line:
        continue

    for x, c in enumerate(line.strip()):
        if c == '#':
            T.add(Pos(x, y))
    y += 1

keys = set()
for p1 in T:
    for p2 in T:
        if p1.y != p2.y:
            continue

        if p1 == p2:
            continue

        dx = abs(p2 - p1).x

        r1 = p1 + Pos(0, dx) 
        r2 = p2 + Pos(0, dx)
        if r1 in T and r2 in T:
            key = ",".join(str(x) for x in sorted([p1, p2, r1, r2]))
            if key in keys:
                continue
            keys.add(key)

            problem1 += 1


keys = set()
for p1 in T:
    for p2 in T:
        if p1 == p2:
            continue

        dp = (p2 - p1)
        dp = Pos(-dp.y, dp.x)

        r1 = p1 + dp
        r2 = p2 + dp
        if r1 in T and r2 in T:

            s = sorted([p1, p2, r1, r2], key=attrgetter('y'))
            s = sorted(s, key=attrgetter('x'))
            key = ",".join(str(x) for x in s)

            if key in keys:
                continue
            keys.add(key)

            problem2 += 1

end = time.time()

print(problem1)
print(problem2)

print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
