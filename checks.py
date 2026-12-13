from machining import estimate
from math import isclose

assert isclose(estimate(25, 100, 15, .35)[2], 1.4959965, rel_tol=1e-6)
assert estimate(50, 120, 60, .2, 42, 1.5)[1] == 3
assert estimate(28.3, 200, 30, .1, 28, .05)[1] == 3
try:
    estimate(25, 100, 15, 0)
except ValueError:
    pass
else:
    raise AssertionError("Zero feed accepted")