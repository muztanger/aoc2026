#!/usr/bin/env pypy3
import sys
import time
import random
from collections import defaultdict, Counter, deque
from common.positions import Pos

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

N=len(D.splitlines())
keys = set()

#A is at 10606,13707
#B is +17,-161 from A
#C is -91,+60 from D
#E is at 10379,13888
#G is +0,-0 from H
#SHOVEL is between F and C
#F is at 9960,13817
#D is between E and B

class Rule:
    def __init__(self, op, key, pos, other1=None, other2=None):
        self.op = op
        self.key = key
        self.pos = pos
        self.other1 = other1
        self.other2 = other2

    @classmethod
    def from_line(Rule, line):
        split = line.split()
        if 'at' in line:

            key = split[0]
            if 'VMMCHR' in line:
                print('here', "key:", key)
            pos = Pos.from_str(split[3])
            return Rule('at', key, pos)

        if 'from' in line:
            key = split[0]
            dp = Pos.from_str(split[2])
            other = split[4]
            keys.add(other)

            return Rule('from', key, dp, other)

        elif 'between' in line:
            key = split[0]
            o1 = split[3]
            keys.add(o1)
            o2 = split[5]
            keys.add(o2)
            return Rule('between', key, None, o1, o2)

    def __str__(self):
        return f"{self.key} is {self.op} {self.pos} {self.other1} {self.other2}"

    def __repr__(self):
        return self.__str__()

rules = []
for line in D.splitlines():
    split = line.split()
    key = split[0]
    keys.add(key)
    rules.append(Rule.from_line(line))

print(len(rules))

found = {}
for rule in rules:
    if rule.op == "at":
        found[rule.key] = rule.pos

print(len(rules), len(found))
        

print(found['VMMCHR'])

def find(key):
    print("find", key)
    i = 0
    while not key in found:
        for rule in rules:
            if rule.key == key:
                if rule.op == 'from':
                    other = find(rule.other1)
                    if not other:
                        return None
                    dp = rule.pos
                    found[key] = other + dp
                elif rule.op == 'between':
                    o1 = find(rule.other1)
                    o2 = find(rule.other2)
                    if not o1 or not o2:
                        return None
                    found[key] = o1.midpoint(o2)
        i += 1

        if i % 100 == 0:
            #print("Loops:", i)
            pass

        if i > 100000:
            print("no convergence for", key)
            return None
            #assert False

    if key in keys:
        keys.remove(key)

    return found[key]
    

problem1 = find("SHOVEL")

print(problem1)

print(keys)

print("keys len", len(keys), " found len", len(found))
keys = keys - set(found.keys())
print("keys len after", len(keys))

for i in range(10000):
    print("i:", i, "len(keys)", len(keys))
    ks = [k for k in keys]
    random.shuffle(ks)
    for key in ks:
        if not key:
            continue
        result = find(key)
        if key in keys:
            keys.remove(key)
        print("keys:", len(keys), "found:", len(found))

print("found after: ", len(found))

print(found)
# TODO Find a large visual X
print(problem2)
end = time.time()

print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
