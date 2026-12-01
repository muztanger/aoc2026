from urllib.request import Request, urlopen
from sys import argv

day = argv[1]

request = Request(f'https://adventofcode.com/2026/day/{day}/input')
request.add_header('Cookie', 'session=53616c7465645f5f2a856b66e6d9d93b995c1ca20eef3ece119db8a4956d2ed2c1b1c2a0ff96730a16fb95128929cc078b145b79d0f4ce2b4e192442a0a61aa4')

with open(f'{day}.in', 'wb') as f:
    content = urlopen(request).read()
    f.write(content)

