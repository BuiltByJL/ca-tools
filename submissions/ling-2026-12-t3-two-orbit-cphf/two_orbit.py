"""Rebuild CPHF(3; 2(q^2+q+1), q, 3) for q = 13 and q = 25. Python 3, standard library only.

Usage: python3 two_orbit.py 13 > CPHF_3_366_13_3.txt
       python3 two_orbit.py 25 > CPHF_3_1302_25_3.txt

Field codes: residues for q = 13; for q = 25 the code r + 5s stands for r + sX with X^2 = X + 3
(the Conway polynomial X^2 + 4X + 2). A vector (x, y, z) is written as x q^2 + y q + z.
"""
import sys

q = int(sys.argv[1])
if q == 13:
    c = 2
    add = lambda a, b: (a + b) % 13
    mul = lambda a, b: a * b % 13
elif q == 25:
    c = 5
    add = lambda a, b: (a + b) % 5 + 5 * ((a // 5 + b // 5) % 5)

    def mul(a, b):
        r, s, u, w = a % 5, a // 5, b % 5, b // 5
        return (r * u + 3 * s * w) % 5 + 5 * ((r * w + s * u + s * w) % 5)
else:
    sys.exit("q must be 13 or 25")

inverse = {a: b for a in range(1, q) for b in range(1, q) if mul(a, b) == 1}
n = q * q + q + 1
points = [(1, 0, 0)]
while True:                                   # P(i+1) = (c z, x, y + z), scaled to leading entry 1
    x, y, z = points[-1]
    v = (mul(c, z), x, add(y, z))
    s = inverse[next(e for e in v if e)]
    v = tuple(mul(s, e) for e in v)
    if v == points[0]:
        break
    points.append(v)
assert len(points) == n == len(set(points))   # one cycle through every point of PG(2, q)

h = n // 3
for multiplier, shift in ((1, 0), (-1, h), (-20, h)):
    row = [points[(multiplier * i + offset) % n] for offset in (0, shift) for i in range(n)]
    print(*(x * q * q + y * q + z for x, y, z in row))
