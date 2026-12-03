#!/usr/bin/python3
from urllib.request import Request, urlopen
from sys import argv

day = argv[1]

with open('session.dat', 'r') as f:
    session = f.readline().strip()
    
    request = Request(f'https://adventofcode.com/2026/day/{day}/input')
    request.add_header('Cookie', f'session={session}')
    
    with open(f'{day}.in', 'wb') as f:
        content = urlopen(request).read()
        f.write(content)

