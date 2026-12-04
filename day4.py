import re
import sys
import time
from collections import defaultdict, Counter, deque
D = sys.stdin.read()
p1 = 0
p2 = 0

start = time.time()

def min_length(barcode):
    for length in range(1, len(barcode) + 1):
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
            if len(counts) == 2 and not '?' in counts:
                all_match = False
                break
         
        if all_match:
            return length

for line in D.splitlines():
    barcode = line.strip()
    length = min_length(barcode)
    p1 += length

p2 = min_length("".join(D.splitlines()).strip())

end = time.time()

print(p1)
print(p2)

print()
print("Time Consumed")
print("% s seconds" % (end - start))
