#!/usr/bin/env pypy3
import sys
import time
from collections import Counter
D = sys.stdin.read()
p1 = 0
p2 = 0

start = time.time()

def min_length(barcode):
    for length in range(1, len(barcode) + 1):

        all_match = True
        for i in range(length):
            subcode = barcode[i::length] 
            counts = Counter(subcode)

            if len(counts) > 2:
                all_match = False
                break
            if len(counts) == 2 and not '?' in counts:
                all_match = False
                break
         
        if all_match:
            return length

    assert False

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
print("% s ms" % (int((end - start) * 1000)))

