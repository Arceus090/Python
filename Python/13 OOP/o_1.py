class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def dist_from_origin(self):
        return (self.x**2 + self.y**2) ** 0.5

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __str__(self):
        return f"P({self.x}, {self.y})"

    def __lt__(self, other):
        return self.dist_from_origin() < other.dist_from_origin()

    def __le__(self, other):
        return self.dist_from_origin() <= other.dist_from_origin()

    def __gt__(self, other):
        return self.dist_from_origin() > other.dist_from_origin()

    def __ge__(self, other):
        return self.dist_from_origin() >= other.dist_from_origin()

    def __eq__(self, other):
        return self.dist_from_origin() == other.dist_from_origin()

    def __ne__(self, other):
        return self.dist_from_origin() != other.dist_from_origin()


p1 = Point(3, 4)
p2 = Point(1, 2)

print("p1:", p1)
print("p2:", p2)

print("Distance of p1 from origin:", p1.dist_from_origin())
print("Distance of p2 from origin:", p2.dist_from_origin())

print("p1 + p2 =", p1 + p2)
print("p1 - p2 =", p1 - p2)

print("Is p1 > p2?", p1 > p2)
print("Is p1 == p2?", p1 == p2)
