#!/usr/bin/env pypy3
import sys
import time
from collections import deque
D = sys.stdin.read()
p1 = 0
p2 = 0

start = time.time()

instructionsString = D.strip().split()

def append(display, x, y):
    return int(str(display) + str(x))

def mult(display, x, y):
    return display * x

def div(display, x, y):
    return display // x

def replace(display, x, y):
    return int(str(display).replace(str(x), str(y)))

def octal(display, x, y):
    return int(str(oct(display)[2:]))

def backspace(display, x, y):
    if display <= 9:
        return 0
    return int(str(display)[0:-1])

operations = {
        "a": append,
        "*": mult,
        "/": div,
        "r": replace,
        "o": octal,
        "b": backspace
}

instructions = []
for op in instructionsString:
    if op.startswith('[*'):
        instructions.append((operations['*'], int(op[2]), 0))
    elif op.startswith('[/'):
        instructions.append((operations['/'], int(op[2]), 0))
    elif op.startswith('[o'):
        instructions.append((operations['o'], 0, 0))
    elif op.startswith('[b'):
        instructions.append((operations['b'], 0, 0))
    elif op[2] == '-':
        instructions.append((operations['r'], int(op[1]), int(op[4])))
    else:
        instructions.append((operations['a'], int(op[1]), 0))

def exec(op, display):
    instr = instructions[op]
    return instr[0](display, instr[1], instr[2])

def run(program):
    display = 0
    for op in program:
        display = exec(op, display)
    return display

def in_range(x):
    for c in [int(c) for c in str(x)]:
        if c >= len(instructions):
            return False
    return True

numbers = set()
q = deque(([x], 1) for x in range(len(instructions)))
while len(q) > 0:
    (program, presses) = q.pop()
    
    if presses > 3:
        continue

    numbers.add(run(program))

    for x in range(len(instructions)):
       q.append((program + [x], presses + 1)) 

p1 = sum(numbers)

q = deque(x for x in numbers)
while len(q) > 0:
    display = q.pop()
    
    # find keypress that leads to new number and is less than 10000
    for op in range(len(instructions)):
        y = exec(op, display)
        if y < 10000 and not y in numbers:
            numbers.add(y)
            q.append(y)

end = time.time()

print("Problem 1:", p1)
print("Problem 2:", sum(numbers))

print()
print("Time Consumed")
print("% s ms" % (int((end - start) * 1000)))
