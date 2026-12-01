"""Offline work-energy checks; not a deployment authorization."""
from itertools import product
from math import isfinite


def energy(mass, speed):
    if not all(isfinite(x) and x >= 0 for x in (mass, speed)):
        raise ValueError("Invalid physical input")
    return mass * speed**2 / 2


def required_force(mass, speed, fraction, distance):
    if not 0 <= fraction <= 1 or not isfinite(distance) or distance <= 0:
        raise ValueError("Invalid work envelope")
    return energy(mass, speed) * fraction / distance


def verify():
    count = failures = 0
    for mass, mph, distance, force in product(
        (1000, 2000, 4000), (30, 50, 80), (4.572, 6.096), (1000, 10000, 50000)
    ):
        speed = mph * 0.44704
        needed = required_force(mass, speed, 0.4, distance)
        feasible = force >= needed
        assert feasible == (force * distance >= 0.4 * energy(mass, speed))
        failures += not feasible
        count += 1
    print(f"Work envelope: {count} cases, {failures} insufficient-force cases")
    count = 0
    for mass, mph, decel in product(
        (1000, 2000, 4000), range(10, 81, 10), (2, 4, 6, 8)
    ):
        speed = mph * 0.44704
        distance = speed**2 / (2 * decel)
        assert abs(mass * decel * distance - energy(mass, speed)) < 1e-6
        count += 1
    print(f"Deceleration work identity: {count} cases passed")
    for bad in (-1, float("nan"), float("inf")):
        try:
            energy(bad, 1)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")
    print("Invalid mass: 3 cases rejected")


if __name__ == "__main__":
    verify()
