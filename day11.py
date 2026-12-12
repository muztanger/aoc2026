#!/usr/bin/env pypy3
import math
import sys
import time
from collections import defaultdict, Counter, deque

D = sys.stdin.read()

start = time.time()

problem1 = 0
problem2 = 0

class Computer:

    def __init__(self, acc, program):
        self.acc = acc
        self.program = program
        self.max_x = None
        self.min_x = None
        self.max_y = None
        self.min_y = None

    def add(self, x):
        self.acc = self.acc + x

    def addg(self, x, y):
        if self.acc > y:
            self.add(x)

    def addl(self, x, y):
        if self.acc < y:
            self.add(x)

    def sub(self, x):
        self.acc = x - self.acc

    def subg(self, x, y):
        if self.acc > y:
            self.sub(x)
        
    def subl(self, x, y):
        if self.acc < y:
            self.sub(x)

    def execute(self):
        for instr in self.program:
            #print("acc", self.acc, "instr", instr)
            if len(instr) == 2:
                instr[0](instr[1])
            elif len(instr) == 3:
                instr[0](instr[1], instr[2])
        return self.acc

    def check_id(self, acc):
        self.acc = acc
        return self.execute()

    def __str__(self):
        return f"Computer(acc={self.acc} x=[{self.min_x}, {self.max_x}] y=[{self.min_y}, {self.max_y}])"

    def set_minmax_x(self, x):
        if self.max_x:
            self.max_x = max(self.max_x, x)
        else:
            self.max_x = x

        if self.min_x:
            self.min_x = min(self.min_x, x)
        else:
            self.min_x = x

    def set_minmax_y(self, y):
        if self.max_y:
            self.max_y = max(self.max_y, y)
        else:
            self.max_y = y

        if self.min_y:
            self.min_y = min(self.min_y, y)
        else:
            self.min_y = y

    @classmethod
    def create(cls, D, acc):
        program = []
        computer = Computer(acc, program)

        #acc = acc + 48 if acc < 460
        #acc = 1538 - acc
        #acc = 2109 - acc if acc > 1055
        #acc = acc + 513
        #acc = acc + -8 if acc > 1554
        #acc = 3937 - acc
        #acc = 4773 - acc if acc > 2385
        #acc = acc + 1 if acc > 2380
        #acc = 4765 - acc if acc < 2382
        #acc = acc + -1 if acc < 2384
        #acc = 4769 - acc if acc < 2385
        #acc = acc + -359
        for line in D.splitlines():
            if not line:
                continue

            split = line.split()
            op = split[3].strip()
            if " if " in line:
                check = split[7].strip()
                y = int(split[8])
                computer.set_minmax_y(y)
                if op == "+":
                    x = int(split[4])
                    computer.set_minmax_x(x)
                    if check == ">":
                        program.append((computer.addg, x, y))
                    elif check == "<":
                        program.append((computer.addl, x, y))
                elif op == "-":
                    x = int(split[2])
                    computer.set_minmax_x(x)
                    if check == ">":
                        program.append((computer.subg, x, y))
                    elif check == "<":
                        program.append((computer.subl, x, y))
            else:
                if op == "+":
                    x = int(split[4])
                    computer.set_minmax_x(x)
                    program.append((computer.add, x))
                elif op == "-":
                    x = int(split[2])
                    computer.set_minmax_x(x)
                    program.append((computer.sub, x))

        return computer


computer = Computer.create(D, 2026)

computer.execute()
problem1 = computer.acc
print(computer)

# ex: Computer(acc=3545 x=[-359, 4773] y=[460, 2385])
# in: Computer(acc=8705065 x=[-148628029810197, 66075693801500] y=[-74702751494486, 49608100256171])

# assuming only one range of numbers -> 2026
a = -8701013
b = -201823455159488 # below

a = 660756938015000

i = a
check = computer.check_id(i)  
step = 1 << int(math.log2(a))
print("step", step)
while abs(step) > 0:
    i -= step
    check = computer.check_id(i) 
    print(step, check)
    if step > 0 and check == 2026:
        step = -(step // 2)
    elif step < 0 and check != 2026:
        step = -(step // 2)
a = i

i = b
check = computer.check_id(i)  
step = 274877906944
while abs(step) > 0:
    i += step
    check = computer.check_id(i) 
    print(step, check)
    if step > 0 and check == 2026:
        step = -(step // 2)
    elif step < 0 and check != 2026:
        step = -(step // 2)

#-201823455159488
#problem1 8705065
#problem2 201823446458475

b = i

print("check a + 1:", computer.check_id(a + 1), "check b - 1", computer.check_id(b - 1))
print("check a:", computer.check_id(a), "check b", computer.check_id(b))
print(i)

problem2 = abs(b - a) + 1


end = time.time()

print("problem1", problem1)
print("problem2", problem2)
assert problem2 > 201823446458476


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
