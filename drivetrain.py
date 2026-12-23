"""Nominal spur gear geometry and measured run energy. Units are mm, J and m."""
from math import isclose


def gear_pair(driver, driven, module=0.5):
    if min(driver, driven, module) <= 0:
        raise ValueError("Tooth counts and module must be positive")
    return driven / driver, module * (driver + driven) / 2


def run_summary(distance_m, energy_j):
    if distance_m <= 0 or energy_j < 0:
        raise ValueError("Invalid run data")
    return energy_j / distance_m


if __name__ == "__main__":
    first, a = gear_pair(20, 100)
    second, b = gear_pair(30, 240)
    ratio = first * second
    assert isclose(ratio, 40) and (a, b) == (30, 67.5)
    print(f"Nominal shaft spacing: {a:g} mm and {b:g} mm")
    print(f"Cam rotation per input revolution: {360 / ratio:g} degrees")
    print(f"Average energy per metre: {run_summary(12.164, 47.287):.3f} J/m")

