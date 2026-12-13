"""Metric cutting-time estimates for turning and drilling."""
import argparse
from math import ceil, pi, isfinite
from decimal import Decimal


def estimate(diameter, length, speed, feed, final=None, depth=None):
    """Return spindle RPM, number of passes and total cutting minutes."""
    inputs = [diameter, length, speed, feed]
    if final is not None or depth is not None:
        inputs.extend([final, depth])
    if not all(x is not None and isfinite(x) and x > 0 for x in inputs):
        raise ValueError("Use positive inputs and supply final and depth together")
    passes = 1
    if final is not None:
        if final >= diameter:
            raise ValueError("Final diameter must be smaller than stock diameter")
        stock, target, cut = map(lambda x: Decimal(str(x)), (diameter, final, depth))
        passes = ceil((stock - target) / (2 * cut))
    rpm = 1000 * speed / (pi * diameter)
    return rpm, passes, passes * length / (feed * rpm)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key, default in dict(diameter=25, length=100, speed=15, feed=.35, final=None, depth=None).items():
        parser.add_argument("--" + key, type=float, default=default)
    try:
        result = estimate(**vars(parser.parse_args()))
    except ValueError as error:
        parser.error(str(error))
    print("%.2f RPM | %d passes | %.3f min" % result)
