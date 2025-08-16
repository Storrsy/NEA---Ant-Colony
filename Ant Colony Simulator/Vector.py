from math import atan2, sin, cos, sqrt, pi, pow
from random import uniform

class Vector:

    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    @staticmethod
    def add(a, b):
        if isinstance(b, Vector):
            return Vector(a.x + b.x, a.y + b.y)
        else:
            return Vector(a.x + b, a.y + b)

    @staticmethod
    def sub(a, b):
        if isinstance(b, Vector):
            return Vector(a.x - b.x, a.y - b.y)
        else:
            return Vector(a.x - b, a.y - b)

    @staticmethod
    def mul(a, b):
        if isinstance(b, Vector):
            return Vector(a.x * b.x, a.y * b.y)
        else:
            return Vector(a.x * b, a.y * b)

    @staticmethod
    def div(a, b):
        if isinstance(b, Vector):
            return Vector(a.x / b.x, a.y / b.y)
        else:
            return Vector(a.x / b, a.y / b)

    @staticmethod
    def Random(value):
        return Vector(uniform(-value, value), uniform(-value, value))

    def xy(self):
        return ( int(self.x), int(self.y) )

    def Magnitude(self):
        return sqrt(self.x * self.x + self.y * self.y)

    def Normalise(self):
        magnitude = self.Magnitude()
        if magnitude > 0:
            return Vector(self.x / magnitude, self.y / magnitude)
        else:
            return Vector()

    def Direction(self):
        theta = atan2(self.y, self.x)
        #theta *= (180 / pi)
        return theta

    def setAngle(self, angle):
        mag = self.Magnitude()
        return Vector(cos(angle) * mag, sin(angle) * mag)

    @staticmethod
    def distance(a, b):
        return sqrt(pow(b.x - a.x, 2) + pow(b.y - a.y, 2))

    @staticmethod
    def withinRange(a, b, dist):
        if abs(a.x - b.x) > dist or abs(a.y - b.y) > dist:
            return False
        squared_dist = dist * dist
        return pow(b.x - a.x, 2) + pow(b.y - a.y, 2) <= squared_dist

    def Scale(self, scalar):
        mag = self.Magnitude()
        if mag == 0:
            return Vector()
        else:
            scaler = scalar / mag
            return Vector(self.x * scaler, self.y * scaler)

    @staticmethod
    def Average(vecs):
        if not vecs:
            return Vector()
        avg = Vector(vecs[0].x, vecs[0].y)
        for vec in vecs[1:]:
            avg = Vector.add(avg, vec)
        return Vector.div(avg, len(vecs))

    def Show(self):
        print(f'({self.x}, {self.y})')

    def Clone(self):
        return Vector(self.x, self.y)

    def Negative(self):
        return Vector(self.x * -1, self.y * -1)

    def NegativeX(self):
        return Vector(-self.x, self.y)

    def NegativeY(self):
        return Vector(self.x, -self.y)

    @staticmethod
    def angleToVector(angle, magnitude):
        dx = magnitude * cos(angle)
        dy = magnitude * sin(angle)
        return Vector(dx, dy)
