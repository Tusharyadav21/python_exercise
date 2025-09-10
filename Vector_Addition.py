class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x},{self.y})"

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector(x, y)


v1 = Vector(4, 5)
v2 = Vector(6, 3)

v3 = v1 + v2
# v3 = Vector(x , y)  given in the __add__ method.s

print(v3)
