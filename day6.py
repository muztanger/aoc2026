#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Pos, Box
from math import sqrt
from copy import copy

D = sys.stdin.read()

start_time = time.time()

problem1 = 0
problem2 = 0

class Node:
    def __init__(self, value):
        self.value = value
        self.pos = -Pos.unit()
        self.connections = set()

    def add_connection(self, connection):
        self.connections.add(connection)

    def has_connection(self, connection):
        return connection in self.connections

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
    if not key in nodes:
        nodes[key] = Node(key)
    
    connections = split[1].split(',')
    for con in connections:
        con_key = int(con)
        if not con_key in nodes:
            nodes[con_key] = Node(con_key)
        nodes[key].add_connection(nodes[con_key])
        nodes[con_key].add_connection(nodes[key])


N = int(sqrt(len(nodes)))

corners = [key for key in nodes if len(nodes[key].connections) == 2]

node_from_position = {}

start = nodes[corners[0]]
p = Pos.zero()
start.set_pos(p)
node_from_position[p] = start

current = start


def walk_to_corner(direction):
    global current, p

    current = next(node for node in current.connections if len(node.connections) == 3 and node.pos == -Pos.unit())
    while len(current.connections) == 3:
        assert current.pos == -Pos.unit()
        p += direction

        current.set_pos(p)
        node_from_position[p] = current

        next_node = None
        for node in [node for node in current.connections if len(node.connections) == 3 and node.pos == -Pos.unit()]:
            next_node = node
            break

        if not next_node:
            break

        current = next_node

def set_corner(direction):
    global current, p, corners

    p += direction 
    for key in corners:
        corner = nodes[key]
        if corner in current.connections and corner.pos == -Pos.unit():
            current = corner

            corner.set_pos(p)
            node_from_position[p] = current

            break

walk_to_corner(Pos.east())
set_corner(Pos.east())

walk_to_corner(Pos.south())
set_corner(Pos.south())

walk_to_corner(Pos.west())
set_corner(Pos.west())

walk_to_corner(Pos.north())

# walk into frame
p += Pos.east() 
Q = deque([p])
while len(Q) > 0:
    p = Q.pop()
    if p in node_from_position:
        continue

    candidates = [k for k in nodes if nodes[k].pos == -Pos.unit()]
    for k in candidates:
        candidate = nodes[k]
        count = 0
        for dp in Pos.cardinal_directions():
            pp = p + dp
            if pp in node_from_position and node_from_position[pp] in candidate.connections:
                count += 1
        if count >= 2:
            candidate.set_pos(p)
            node_from_position[p] = candidate

            for dp in Pos.cardinal_directions():
                pp = p + dp
                Q.append(pp)
            break

problem1 = node_from_position[Pos(N // 2, N // 2)].value
print("problem1:", problem1)

# problem 2

known_lights = {}
if N == 3: #example
    known_lights[1] = Pos(11, 20)
    known_lights[2] = Pos(10, 22)
    known_lights[3] = Pos(12, 20)
else:
    known_lights[1] = Pos(47, 30)
    known_lights[2] = Pos(29, 59)
    known_lights[3] = Pos(56, 35)

# translate, flip, rotate until coordinates match

def rotate():
    # rotate 90
    # xp =  cos(90) * x + sin(90) * y = y
    # yp = -sin(90) * x + cos(90) * y = -x
    min_y = 0
    for k in nodes:
        n = nodes[k]
        rp = Pos(n.pos.y, -n.pos.x)
        min_y = min(rp.y, min_y)
        n.set_pos(rp)

    # translate so that all positive
    for k in nodes:
        n = nodes[k]
        n.set_pos(n.pos - Pos(0, min_y))


def flip():
    global nodes
    min_y = sys.maxsize
    for node in nodes.values():
        node.set_pos(node.pos * Pos(1, -1))
        min_y = min(min_y, node.pos.y)

    # transalte so that all positive
    for node in nodes.values():
        node.set_pos(node.pos - Pos(0, min_y))


def check_123():
    global nodes

    is_match = True

    # translate node 1 to known_lights 1
    dp = known_lights[1] - nodes[1].pos

    for i in range(1, 1 + 3):
        if nodes[i].pos + dp != known_lights[i]:
            is_match = False
            break

    if is_match:
        print("problem2:", nodes[2026].pos + dp)


check_123()
for i in range(4):
    rotate()
    if i != 3:
        check_123()

flip()
check_123()

for _ in range(3):
    rotate()
    check_123()

end_time = time.time()


print()
print("Time Consumed")
print("% s ms" % (int((end_time - start_time) * 1000)))
