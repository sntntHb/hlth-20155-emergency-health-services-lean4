import random
from fractions import Fraction
rng = random.Random(20155)
for _ in range(5000):
    N = Fraction(rng.randint(50, 2000), 1); t1 = Fraction(rng.randint(1, 10), 1); t0 = t1 + Fraction(rng.randint(1, 15), 1)
    assert N * t0 - N * t1 == N * (t0 - t1) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(12000, 60) - Fraction(12000, 200) == 140
print("HLTH-20155 VERIFY_ALL_PASS (5000 trials)")
