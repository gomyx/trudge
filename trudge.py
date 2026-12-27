#!/usr/bin/env python3
"""trudge: distance walked from a step count."""
import sys


def calc(steps, height_cm):
    """trudge takes steps, height_cm."""
    return round(steps*height_cm*0.414/100000, 2)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: trudge.py steps height_cm")
    trudge_in = [float(x) for x in sys.argv[1:]]
    print(calc(*trudge_in), "km walked")
