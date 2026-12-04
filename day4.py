import re
import sys
from collections import defaultdict, Counter, deque
D = sys.stdin.read()
p1 = 0
p2 = 0

def min_length(barcode):
    q = deque([1])
    while len(q) > 0:
        length = q.pop()

        if length > len(barcode):
            print("NOT FOUND")
            break
    
        all_match = True
        for i in range(0, length):
            subcode = barcode[i::length] 
            counts = Counter(subcode)
            # print(subcode, counts)
            if len(counts) > 2:
                all_match = False
                break
            if len(counts) == 2 and not '.' in counts:
                all_match = False
                break
         
        if all_match:
            return length

        # if we found nothing to push try with longer instruction
        q.append(length + 1)


for line in D.splitlines():
    barcode = line.strip().replace('?', '.')
    length = min_length(barcode)
    p1 += length

p2 = min_length("".join(D.splitlines()).strip().replace('?', '.'))

print(p1)
print(p2)

