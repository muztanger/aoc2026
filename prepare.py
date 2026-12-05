#!/usr/bin/python3
from pathlib import Path
from shutil import copyfile, copymode
from sys import argv
from urllib.request import Request, urlopen
import os

day = argv[1]

if not day:
    print("syntax: ./prepare.py <day>")
    exit

in_file = f'{day}.in'
if not Path(in_file).is_file():
    with open('session.dat', 'r') as f:
        session = f.readline().strip()
        
        request = Request(f'https://adventofcode.com/2026/day/{day}/input')
        request.add_header('Cookie', f'session={session}')
        
        with open(in_file, 'wb') as f:
            content = urlopen(request).read()
            f.write(content)

        print(f"Input file {in_file} updated")
else:
    print(f"Input file {in_file} already exist")
    exit

template_file = Path("template.py")
day_file = Path(f"day{day}.py")

if not template_file.is_file():
    print(f"Template file {template_file} is not found")
    exit

if not day_file.is_file():
    print(template_file, "->", day_file)
    copyfile(template_file, day_file)
    copymode(template_file, day_file)
else:
    print(f"Day file {day_file} already exist")
    exit

