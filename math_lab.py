from math import isqrt


def experiment():
    # Tiny public educational lattice; exhaustive nearest-point search.
    target = (13, 11)
    points = [(4 * a + b, a + 3 * b) for a in range(-5, 6) for b in range(-5, 6)]
    nearest = min(points, key=lambda p: sum((x - y) ** 2 for x, y in zip(p, target)))
    n = 15
    factor = next(i for i in range(2, isqrt(n) + 1) if n % i == 0)
    return {
        "toy_lattice_target": target,
        "nearest_point_in_bounded_grid": nearest,
        "toy_integer": n,
        "factors": [factor, n // factor],
        "scope": "Toy classical mathematics, not a quantum attack",
    }
