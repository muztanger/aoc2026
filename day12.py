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
        assert x == y
        self.box = Box(x, y)

        self.mundane = mundane
        self.recursive = recursive
        assert len(recursive[0]) == self.box.width()
        assert len(recursive) == self.box.height()

        self.entrances = set()
        for p in self.box.get_border_positions():
            if self.mundane[p.y][p.x] == '.':
                self.entrances.add(p)

        left = Pos(0, y // 2)
        assert left in self.entrances

        top = Pos(x // 2, 0)
        assert top in self.entrances

        right = Pos(x - 1, y // 2)
        assert right in self.entrances

        bottom = Pos(x // 2, y - 1)
        assert bottom in self.entrances

        self.costs = {}
        for p1 in self.entrances:
            for p2 in self.entrances:
                if p1 == p2:
                    continue
                if (p1, p2) in self.costs:
                    continue
                self.costs[(p1, p2)] = self.mundane_search(p1, p2)
                self.costs[(p2, p1)] = self.costs[(p1, p2)]

        assert 12 == len(self.costs)

        self.in_out_cost = {
                # (direction in, direction out)
                (Pos.east(), Pos.east()): self.costs[(left, right)],
                (Pos.east(), Pos.south()): self.costs[(left, bottom)],
                (Pos.east(), Pos.north()): self.costs[(left, top)],

                (Pos.south(), Pos.east()): self.costs[(top, right)],
                (Pos.south(), Pos.south()): self.costs[(top, bottom)],
                (Pos.south(), Pos.west()): self.costs[(top, left)],

                (Pos.west(), Pos.south()): self.costs[(right, bottom)],
                (Pos.west(), Pos.west()): self.costs[(right, left)],
                (Pos.west(), Pos.north()): self.costs[(right, top)],

                (Pos.north(), Pos.east()): self.costs[(bottom, right)],
                (Pos.north(), Pos.west()): self.costs[(bottom, left)],
                (Pos.north(), Pos.north()): self.costs[(bottom, top)],
            } 


    def mundane_search(self, p1, p2):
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

            for dp in Pos.cardinal_directions():
                pp = p + dp
                if self.box.contains(pp):
                    if self.mundane[pp.y][pp.x] == '.':
                        q.append((pp, cost + 1))
        
        if not is_path_found:
            return None

        return total_cost

    def search_borders(self, rooms):
        costs = {}
	#                 (Pos.east(), Pos.east()): self.costs[(left, right)],
	#                 (Pos.east(), Pos.south()): self.costs[(left, bottom)],
	#                 (Pos.east(), Pos.north()): self.costs[(left, top)],
	# 
	#                 (Pos.south(), Pos.east()): self.costs[(top, right)],
	#                 (Pos.south(), Pos.south()): self.costs[(top, bottom)],
	#                 (Pos.south(), Pos.west()): self.costs[(top, left)],
	# 
	#                 (Pos.west(), Pos.south()): self.costs[(right, bottom)],
	#                 (Pos.west(), Pos.west()): self.costs[(right, left)],
	#                 (Pos.west(), Pos.north()): self.costs[(right, top)],
	# 
	#                 (Pos.north(), Pos.east()): self.costs[(bottom, right)],
	#                 (Pos.north(), Pos.west()): self.costs[(bottom, left)],
	#                 (Pos.north(), Pos.north()): self.costs[(bottom, top)],

	# e e
        # e s



    def recursive_search_1(self, p1, p2, ):
        pass

    def recursive_search(self, p1, p2, levels, rooms):
        assert self.box.contains(p1)
        assert self.box.contains(p2)
        print("recursive_search", p1, p2, levels)

        # 92tt9
        # 2929t
        # TTt2T
        # ttt29
        # 99t9t

        # Lets explode the levels!
        n = self.box.width()
        N = pow(n, levels + 1)
        print(n, levels + 1, N)

        G = [[0] * N for _ in range(N)]
        #print(len(G), len(G[0]), G)
        nb = pow(n, levels)
        print("nb:", nb)

        for y in range(n):
            for x in range(n):
                p = Pos(x * nb, y * nb)
                self.explode(self.recursive[y][x], p, levels, rooms, G)

        for y in range(N):
            line = ""
            for x in range(N):
                line += G[y][x]
            print(line)

        # Lets find paths!
#         mem = {}
#         start = (p1, dp, 0, level) for dp in Pos.cardinal_directions() if self.box.contains(p1 + dp)
# 
#         costs = {}
#         for p, dp, cost in start:
#             costs[p] = cost
# 
#         Q = dequeue(start)
# 
#         while len(dequeue) > 0:
#             p, d_in, cost = dequeue.pop()
# 
#             if not (p, d_in) in costs:
#                 costs[(p, d_in)] = cost
# 
#             if cost > costs[(p, d_in)]:
#                 continue
# 
#             # if we are on the right border
#             if not self.box.contains(p + Pos.right()):
#                 pass




    def __str__(self):
        rec_str = ""
        # TODO print more pretty
        #for _ in range(self.box.width()):
            #rec_str = 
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

levels = 1
t_room.recursive_search(Pos(0, 0), Pos(3, 3), levels, R)
#print(R)

end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
