#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter
D = sys.stdin.read()
p1 = 0
p2 = 0

start = time.time()
M = defaultdict(int)
for line in D.splitlines():
    x = int(line.strip())
    M[x] += 1

S = sorted(M.items(), key=lambda kv : kv[1], reverse=True)

p1 = S[0][0] * S[1][0] * S[2][0]
p2 = S[-1][0] * S[-2][0] * S[-3][0]

end = time.time()

print(p1)
print(p2)

print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))

