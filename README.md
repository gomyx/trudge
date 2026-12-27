# trudge

Clock page CLK2612270030A, published 2026-12-27 00:30 UTC.

Ten thousand steps is a different journey for every pair of legs.

`trudge` is a tiny tool that reports the distance walked from a step count and then exits.

## Behaviour

`trudge` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

## Code

All of `trudge.py`, ready to copy:

```python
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
```
## Table

These figures came out of `trudge.py` itself.

| steps | height_cm | trudge says |
|---|---|---|
| 2000 | 150 | 1.24 km walked |
| 2000 | 160 | 1.32 km walked |
| 2000 | 170 | 1.41 km walked |
| 2000 | 180 | 1.49 km walked |
| 2000 | 190 | 1.57 km walked |
| 5000 | 150 | 3.1 km walked |
| 5000 | 160 | 3.31 km walked |
| 5000 | 170 | 3.52 km walked |
| 5000 | 180 | 3.73 km walked |
| 5000 | 190 | 3.93 km walked |
| 8000 | 150 | 4.97 km walked |
| 8000 | 160 | 5.3 km walked |
| 8000 | 170 | 5.63 km walked |
| 8000 | 180 | 5.96 km walked |
| 8000 | 190 | 6.29 km walked |
| 10000 | 150 | 6.21 km walked |
| 10000 | 160 | 6.62 km walked |
| 10000 | 170 | 7.04 km walked |
| 10000 | 180 | 7.45 km walked |
| 10000 | 190 | 7.87 km walked |
| 15000 | 150 | 9.31 km walked |
| 15000 | 160 | 9.94 km walked |
| 15000 | 170 | 10.56 km walked |
| 15000 | 180 | 11.18 km walked |
| 15000 | 190 | 11.8 km walked |

## Quick start

One call of `trudge` looks like this:

```sh
python3 trudge.py 8000 170
```

`trudge` prints:

```
5.63 km walked
```

Pass steps, height_cm, in that sequence, each as a number.

## Assumptions

Stride is estimated as a fixed share of body height. Pacing out a known distance gives a better personal figure.

## Sample calls

Here is `trudge` at a shell prompt, one call per grid row.

```console
$ python3 trudge.py 2000 150
1.24 km walked
$ python3 trudge.py 2000 160
1.32 km walked
$ python3 trudge.py 2000 170
1.41 km walked
$ python3 trudge.py 2000 180
1.49 km walked
$ python3 trudge.py 2000 190
1.57 km walked
$ python3 trudge.py 5000 150
3.1 km walked
$ python3 trudge.py 5000 160
3.31 km walked
$ python3 trudge.py 5000 170
3.52 km walked
$ python3 trudge.py 5000 180
3.73 km walked
$ python3 trudge.py 5000 190
3.93 km walked
$ python3 trudge.py 8000 150
4.97 km walked
$ python3 trudge.py 8000 160
5.3 km walked
$ python3 trudge.py 8000 170
5.63 km walked
$ python3 trudge.py 8000 180
5.96 km walked
$ python3 trudge.py 8000 190
6.29 km walked
$ python3 trudge.py 10000 150
6.21 km walked
$ python3 trudge.py 10000 160
6.62 km walked
$ python3 trudge.py 10000 170
7.04 km walked
$ python3 trudge.py 10000 180
7.45 km walked
$ python3 trudge.py 10000 190
7.87 km walked
$ python3 trudge.py 15000 150
9.31 km walked
$ python3 trudge.py 15000 160
9.94 km walked
$ python3 trudge.py 15000 170
10.56 km walked
$ python3 trudge.py 15000 180
11.18 km walked
$ python3 trudge.py 15000 190
11.8 km walked
```

## As a module

`calc` in `trudge.py` returns the bare number, so other code can use it:

```python
>>> from trudge import calc
>>> calc(8000.0, 170.0)
5.63
```

