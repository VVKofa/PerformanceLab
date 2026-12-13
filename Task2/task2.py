import sys
from fractions import Fraction

with open(sys.argv[1], "r") as file:
    x0, y0 = file.readline().split()
    a, b = file.readline().split()

x0 = Fraction(x0)
y0 = Fraction(y0)
a = Fraction(a)
b = Fraction(b)

with open(sys.argv[2], "r") as file:
    for line in file:
        x, y = line.split()

        x = Fraction(x)
        y = Fraction(y)

        result = (x - x0)**2 / a**2 + (y - y0)**2 / b**2

        if result == 1:
            print(0)
        elif result < 1:
            print(1)
        else:
            print(2)
