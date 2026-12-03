import sys
from collections import defaultdict, Counter
D = sys.stdin.read()
p1 = 0
p2 = 0

class Pos:

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Pos(self.x - other.x, self.y - other.y)

    def __abs__(self):
        return Pos(abs(self.x

T = []
y = 0
for line in D.splitlines():
    if not line:
        continue

    for x, c in enumerate(line.strip()):
        if c == '#':
            T.append((x, y))
    y += 1

for i in range(0, len(T)):
    for j in range(i + 1, len(T)):
        if T[i][1] != T[j][1]:
            # not the same row
            continue

        dx = T[j][0] - T[i][0]
        for k in range(j + 1, len(T)):
            for l in range(k + 1, len(T)):
                if T[k][1] - T[i][1] != dx:
                    # not square
                    continue

                if T[i][1] == T[j][1] and T[i][0] == T[k][0] and T[j][0] == T[l][0] and T[k][1] == T[l][1]:
                    p1 += 1
                    print((T[i], T[j], T[k], T[l]))



print(p1)
#print(p2)

