#!/usr/bin/env pypy3
import sys
import time
from collections import defaultdict, Counter, deque
from common.positions import Pos, Box

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

class Room:
    def __init__(self, name, recursive, mundane):
        self.name = name

        x = len(mundane[0])
        y = len(mundane)
        self.box = Box(x, y)

        self.mundane = mundane
        self.recursive = recursive
        assert len(recursive[0]) == self.box.width()
        assert len(recursive) == self.box.height()

        self.entrances = set()
        for p in self.box.get_border_positions():
            if self.mundane[p.y][p.x] == '.':
                self.entrances.add(p)

        self.costs = {}
        # TODO find all minimal path lengths between pairs of entrances
        for p1 in self.entrances:
            for p2 in self.entrances:
                if p1 == p2:
                    continue
                if (p1, p2) in self.costs:
                    continue
                self.costs[(p1, p2)] = self.search(p1, p2)
                self.costs[(p2, p1)] = self.costs[(p1, p2)]

        #print(self.costs)
                

    def search(self, p1, p2):
        R = Pos(1, 0)
        D = Pos(0, 1)
        L = Pos(-1, 0)
        U = Pos(0, -1)
        dirs = [R, D, L, U]

        assert self.mundane[p1.y][p1.x] == '.'
        assert self.mundane[p2.y][p2.x] == '.'

        total_cost = sys.maxsize
        is_path_found = False

        q = deque([(p1, 0)])
        visited = {p1: 0}
        while len(q) > 0:
            p, cost = q.popleft()
            
            if p == p2:
                total_cost = min(total_cost, cost)
                is_path_found = True
                continue

            if p in visited and visited[p] < cost:
                continue

            visited[p] = cost

            for dp in dirs:
                pp = p + dp
                if self.box.contains(pp):
                    if self.mundane[pp.y][pp.x] == '.':
                        q.append((pp, cost + 1))
        
        if not is_path_found:
            return None

        return total_cost




    def __str__(self):
        return f"Room '{self.name}'\n\n{self.mundane}\n\n{self.recursive}"

    def __repr__(self):
        return self.__str__()

    @classmethod
    def create(cls, room):
        split = list(map(lambda s: s.strip(), room.split('\n\n')))
        #print(split)
        name = split[0].split('"')[1]
        recursive = split[1].split('\n')
        mundane = split[2].split('\n')
        return Room(name, recursive, mundane)


rooms = D.split('\n\n\n')
R={}
for room in rooms:
    r = Room.create(room)
    R[r.name] = r

# Check the assumption that all rooms have the same entrances and size
t_room = R['T']
for r in R:
    other = R[r]
    assert t_room.entrances == other.entrances
    assert t_room.box == other.box

#print(R)

end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
