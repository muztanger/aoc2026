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
password = seed[start:start + length]
print("password", password)

# oh no! the start is a lot further away!
print("problem 2")
seed = lines[0].split()[1].strip()
start = int(lines[1].split(':')[1].strip()) # + 100000000000000
length = int(lines[2].split(':')[1].strip())
print(seed, start, length)

def copies_and_start(index):
    i = len(seed)
    k = 1
    while i < index:
        i += k
        k += 1
    return (k, i)

# Let's go backwards!
index = start
while index > len(seed):
    # where did i come from?
    # i was copied from the last substr in reversed order

    # find how many times a copy was done to go to i
    (c, s) = copies_and_start(index)
    print("index:", index, "copies:", c, "start:", s)

    # 60
    # 59->60
    # 41->59
    # 40->41
    # 26










print(i, j, k)


end_time = time.time()

#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end_time - start_time) * 1000)))
