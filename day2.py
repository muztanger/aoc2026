#!/usr/bin/env pypy3
import sys
import time

from collections import defaultdict, Counter, deque
D = sys.stdin.read()
p1 = 0
p2 = 0


start = time.time()

for line in D.splitlines():
    program = line.strip()
    break

colors = "roygbv"
steps = {}
for x in colors:
    for y in colors:
        if x == y:
            steps[(x, y)] = 6
        else:
            z = colors.find(x)
            q = colors.find(y)
            if z > q:
                d = 6 - z + q
            else:
                d = q - z
            steps[(x, y)] = d


a = 'r'
for c in program:
    p1 += steps[(a, c)]
    a = c

q = deque([(0, 0, 'r', Counter(program))])
mem = defaultdict(int)
while len(q) > 0:
    (total, jumps, current, counts) = q.popleft()

    if mem[jumps] > total:
        continue

    mem[jumps] = max(mem[jumps], total)

    if sum(counts.values()) == 0:
        continue

    for c in colors:
        if counts[c] > 0:
            new_counts = counts.copy()
            new_counts[c] -= 1
            q.append((total + steps[(current, c)], jumps + 1, c, new_counts))


p2 = max(mem.values())

end = time.time()

print(p1)
print(p2)

print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
