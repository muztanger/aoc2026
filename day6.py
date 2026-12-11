#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Pos
from math import sqrt
from copy import copy

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

class Node:
    def __init__(self, value):
        self.value = value
        self.pos = Pos(-1, -1)
        self.connections = set()

    def add_connection(self, connection):
        self.connections.add(connection)

    def set_pos(self, pos):
        self.pos = pos

    def __str__(self):
        return f"{self.value}: {self.pos} -> {self.connections}"

    def __repr__(self):
        conns = ','.join(str(x.value) for x in self.connections) 
        return f"{self.value}@{self.pos} -> {conns}"

    def __eq__(self, other):
        return self.value == other.value

    def __hash__(self):
        return self.value.__hash__()

    def __lt__(self, other):
        return self.value.__lt__(other.value)

nodes = {}
for line in D.splitlines():
    split = line.split('-')
    key = int(split[0])
    nodes[key] = Node(key)
    
    connections = split[1].split(',')
    for con in connections:
        con_key = int(con)
        if not con_key in nodes:
            nodes[con_key] = Node(con_key)
        nodes[key].add_connection(nodes[con_key])
        nodes[con_key].add_connection(nodes[key])

N = int(sqrt(len(nodes)))
print("N", N)

center = Pos(N // 2, N // 2)
for node in nodes.values():
    node.set_pos(copy(center))

def is_spread():
    P = set()
    for key in nodes:
        n = nodes[key]
        if n.pos in P:
            return False
        P.add(n.pos)
    return True

dirs = [Pos(1,0), Pos(0,1), Pos(-1,0), Pos(0,-1)]
Q = deque(n for n in nodes)
while len(Q) > 0:
    node = Q.pop()
    
    # all nodes are spread
    if is_spread():
        continue



end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
