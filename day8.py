#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque

D = sys.stdin.read()

start_time = time.time()

problem1 = 0
problem2 = 0

#Seed: abcde
#Password start: 60
#Password length: 8

lines = D.splitlines()
seed = lines[0].split()[1].strip()
start = int(lines[1].split(':')[1].strip())
length = int(lines[2].split(':')[1].strip())
print(seed, start, length)

i = 0
while len(seed) < start + length + 1:
    n = i + i + 1
    substr = seed[i:n]
    substr = substr[::-1]
    print("seed", seed, "sub:", substr, "i", i, "n", n)
    seed += substr
    i += 1

start -= 1
print(len(seed), start, length)
password = seed[start:start + length]
print("password", password)

end_time = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end_time - start_time) * 1000)))
