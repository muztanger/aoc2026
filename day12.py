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

    def __str__(self):
        return f"Room '{self.name}'\n\n{self.mundane}\n\n{self.recursive}"

    def __repr__(self):
        return self.__str__()

    @classmethod
    def create(cls, room):
        split = list(map(lambda s: s.strip(), room.split('\n\n')))
        print(split)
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

print(R)

end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
