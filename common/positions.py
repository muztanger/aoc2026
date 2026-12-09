class Pos:

    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Pos(self.x - other.x, self.y - other.y)

    def __abs__(self):
        return Pos(abs(self.x), abs(self.y))

    def switch(self):
        return Pos(self.y, self.x)

    def manhattan(self, other):
        return abs(self.x - other.x) + abs(self.y - other.y)

    def dist(self, other):
        return math.dist([self.x, self.y], [other.x, other.y])

    def midpoint(self, other):
        return Pos((self.x + other.x) / 2, (self.y + other.y) / 2)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash(str(self))

    def __lt__(self, other):
        if self.x < other.x:
            return True
        if self.y < other.y:
            return True
        return False

    def __copy__(self):
        return Pos(self.x, self.y)

    @classmethod
    def from_str(Pos, value):
        #123,456
        #+23,-98
        split = [int(x.replace("+", "")) for x in value.split(',')]
        return Pos(split[0], split[1])

class Box:

    def __init__(self, width, height):
        assert width > 0
        assert height > 0

        self.min = Pos(0,0)
        self.max = Pos(width - 1, height - 1)

    def __str__(self):
        return f"[{self.min}, {self.max}]"

    def __repr__(self):
        return self.__str__()

    def contains(self, pos):
        return (pos.x >= self.min.x 
                and pos.x <= self.max.x 
                and pos.y >= self.min.y 
                and pos.y <= self.max.y)

    def get_positions(self):
        for y in range(self.min.y, self.max.y + 1):
            for x in range(self.min.x, self.max.x + 1):
                yield Pos(x, y)

