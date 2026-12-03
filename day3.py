import math
import sys
import time
from collections import defaultdict, Counter
from operator import attrgetter
D = sys.stdin.read()
problem1 = 0
problem2 = 0

start = time.time()

class Pos:

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Pos(self.x - other.x, self.y - other.y)

    def __abs__(self):
        return Pos(abs(self.x), abs(self.y))

    def switch(self):
        return Pos(self.y, self.x)

    def manhattan(self, other):
        return abs(self.x - other.x) + abs(self.y - other.y)

    def dist(self, other):
        return math.dist([self.x, self.y], [other.x, other.y])

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash(str(self))

    def __lt__(self, other):
        if self.x < other.x:
            return True
        if self.y < other.y:
            return True
        return False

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
print("% s seconds" % (end - start))
