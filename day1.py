import sys
from collections import defaultdict, Counter
D = sys.stdin.read()
p1 = 0
p2 = 0
M = defaultdict(int)
for line in D.splitlines():
    x = int(line.strip())
    M[x] += 1
S = sorted(M.items(), key=lambda kv: kv[1],reverse=True)
p1 = S[0][0] * S[1][0] * S[2][0]
print(S)
S = sorted(M.items(), key=lambda kv: kv[1])
p2 = S[0][0] * S[1][0] * S[2][0]
print(p1)
print(p2)

