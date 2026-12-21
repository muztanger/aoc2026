class Pos:


    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def zero(cls):
        return cls(0, 0)

    @classmethod
    def unit(cls):
        return cls(1, 1)

    @classmethod
    def east(cls):
        return cls(1, 0)

    @classmethod
    def south(cls):
        return cls(0, 1)

    @classmethod
    def west(cls):
        return cls(-1, 0)

    @classmethod
    def north(cls):
        return cls(0, -1)

    @classmethod
    def south_east(cls):
        return cls.south() + cls.east()

    @classmethod
    def south_west(self):
        return cls.south() + cls.west()

    @classmethod
    def north_west(cls):
        return cls.north() + cls.west()

    @classmethod
    def north_east(cls):
        return cls.north() + cls.east()

    @classmethod
    def cardinal_directions(cls):
        return [cls.east(), cls.south(), cls.west(), cls.north()]

    @classmethod
    def compass_directions(cls):
        return [cls.east(), cls.south_east(), cls.south(), cls.south_west(), cls.west(), cls.north_west(), cls.north(), cls.north_east()]
        
    @classmethod
    def diagonals(cls):
        return [cls.south_east(), cls.south_west(), cls.north_west(), cls.north_east()]
    
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Pos(self.x - other.x, self.y - other.y)

    def __neg__(self):
        return Pos(-self.x, -self.y)

    def __abs__(self):
        return Pos(abs(self.x), abs(self.y))

    def __mul__(self, other):
        return Pos(self.x * other.x, self.y * other.y)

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

    def __eq__(self, other):
        return self.min == other.min and self.max == other.max

    def __hash__(self):
        return hash(str(self))

    def __str__(self):
        return f"[{self.min}, {self.max}]"

    def __repr__(self):
        return self.__str__()

    def width(self):
        return self.max.x - self.min.x + 1

    def height(self):
        return self.max.y - self.min.y + 1

    def contains(self, pos):
        return (pos.x >= self.min.x 
                and pos.x <= self.max.x 
                and pos.y >= self.min.y 
                and pos.y <= self.max.y)

    def get_positions(self):
        for y in range(self.min.y, self.max.y + 1):
            for x in range(self.min.x, self.max.x + 1):
                yield Pos(x, y)

    def get_top_positions(self):
        for x in range(self.min.x, self.max.x + 1):
            yield Pos(x, self.min.y)

    def get_left_positions(self):
        for y in range(self.min.y, self.max.y + 1):
            yield Pos(self.min.x, y)

    def get_right_positions(self):
        for y in range(self.min.y, self.max.y + 1):
            yield Pos(self.max.x, y)

    def get_bottom_positions(self):
        for x in range(self.min.x, self.max.x + 1):
            yield Pos(x, self.max.y)

    def get_border_positions(self):
        for p in get_top_positions():
            yield p

        # left (excluding top and bottom)
        for y in range(self.min.y + 1, self.max.y):
            yield Pos(self.min.x, y)

        # right (excluding top and bottom)
        for y in range(self.min.y + 1, self.max.y):
            yield Pos(self.max.x, y)

        for p in self.get_bottom_positions():
            yield p


