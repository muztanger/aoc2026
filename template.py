#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0
for line in D.splitlines():
    pass

end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
