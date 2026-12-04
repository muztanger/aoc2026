import re
import sys
from collections import defaultdict, Counter, deque
D = sys.stdin.read()
p1 = 0
p2 = 0

def match(instruction, barcode):
    #print("-->", instruction, barcode)
    n = len(instruction) - len(barcode) % len(instruction) 
    barcode = barcode + instruction[-n:]
    instruction = instruction * (len(barcode) // len(instruction))
    m = re.match("^" + barcode + "$", instruction)
    #print(instruction, barcode, m)
    return m
        
barcodes = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
roybv""".split()

instructions = """rgb
vr
ovyvo
bvbg
b
r
ray""".split()

#for i, barcode in enumerate(barcodes):
#    match(instructions[i], barcode.replace('?', '.'))
    
colors = "roygbv"
for line in D.splitlines():
    barcode = line.strip().replace('?', '.')
    
    # find instruction
    if barcode[0] == '.':
        q = deque(str(c) for c in colors)
    else:
        q = deque(str(barcode[0]))

    while len(q) > 0:
        instruction = q.popleft()
        #print("instruction:", instruction)

        if len(instruction) > len(barcode):
            break
    
        if match(instruction, barcode):
            p1 += len(instruction)
            #print('FOUND MATCH')
            break

        if barcode[len(instruction) % len(barcode)] == '.':
            for c in colors:
                q.append(instruction + c)
        else:
            q.append(instruction + barcode[len(instruction) % len(barcode)])



print(p1)
#print(p2)

