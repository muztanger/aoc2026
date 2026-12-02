import sys
from collections import defaultdict, Counter, deque
D = sys.stdin.read()
p1 = 0
p2 = 0
for line in D.splitlines():
    program = line.strip()
    break
#program = "vrvbvg"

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
counts = Counter(program)
q = deque([(0, 0, 'r', counts)])
tot_jumps = counts.total()
max_mem = defaultdict(int)
while len(q) > 0:
    (total, jumps, current, counts) = q.popleft()

    if max_mem[jumps] > total:
        continue

    max_mem[jumps] = max(max_mem[jumps], total)

    if counts.total() == 0:
        continue

    for c in colors:
        if counts[c] > 0:
            new_counts = counts.copy()
            new_counts[c] -= 1
            q.append((total + steps[(current, c)], jumps + 1, c, new_counts))


p2 = sorted(max_mem.values())[-1]

print(p1)
print(p2)

