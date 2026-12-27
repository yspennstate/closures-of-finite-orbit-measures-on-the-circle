"""Distribution function of one orbit of doubling (exact integer arithmetic).

y = 1/(2^n-1), z = 1/3, R = 2^j, k uniform in 1..R.  Writes TikZ coordinates
for the orbit of z + k y and prints two exact checks.
"""
import random
from fractions import Fraction

n, j = 400, 200
q = 2**n - 1
R = 2**j
assert q % 3 == 0
norm = lambda m: min(m % q, -m % q)
orbit_y = [pow(2, i, q) for i in range(n)]
assert sum(4 * norm(m) >= q for m in orbit_y) == 2              # kappa = 2/n
assert sum(R * norm(m) >= q for m in orbit_y) == j              # p = j/n
random.seed(1)
k = random.randint(1, R)
x = q // 3 + k
pts = sorted(x * m % q for m in orbit_y)
assert len(set(pts)) == n
out, prev = ["(0,0)"], 0
sup = 0.0
for i, m in enumerate(pts):
    t = float(Fraction(m, q))
    out.append(f"({t:.4f},{i / n:.4f})")
    out.append(f"({t:.4f},{(i + 1) / n:.4f})")
out.append("(1,1)")
open("orbit_cdf_points.tex", "w").write("\\draw[thick] " + "--".join(out) + ";\n")
near = [sum(abs(Fraction(m, q) - c) < Fraction(1, 100) for m in pts) for c in (Fraction(1, 3), Fraction(2, 3))]
print("points", n, "within 1/100 of 1/3 and 2/3:", near)
