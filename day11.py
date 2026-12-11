#!/usr/bin/env pypy3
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

        self.operations = {
            "add": self.add,
            "addg": self.addg,
            "addl": self.addl,
            "sub": self.sub,
            "subg": self.subg,
            "subl": self.subl
        }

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
            print("acc", self.acc, "instr", instr)
            if len(instr) == 2:
                instr[0](instr[1])
            elif len(instr) == 3:
                instr[0](instr[1], instr[2])

    def __str__(self):
        return "acc=" + str(self.acc)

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
                if op == "+":
                    x = int(split[4])
                    y = int(split[8])
                    if check == ">":
                        program.append((computer.addg, x, y))
                    elif check == "<":
                        print(split, op, check, x, y)
                        program.append((computer.addl, x, y))
                elif op == "-":
                    x = int(split[2])
                    y = int(split[8])
                    if check == ">":
                        program.append((computer.subg, x, y))
                    elif check == "<":
                        print(split, op, check, x, y)
                        program.append((computer.subl, x, y))
            else:
                if op == "+":
                    x = int(split[4])
                    program.append((computer.add, x))
                elif op == "-":
                    x = int(split[2])
                    program.append((computer.sub, x))

        return computer





computer = Computer.create(D, 2026)

computer.execute()
problem1 = computer.acc
print(computer)

end = time.time()

print(problem1)
#print(problem2)


print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
