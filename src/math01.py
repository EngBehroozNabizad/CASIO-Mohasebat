# Math and numeric input test
import math


def is_finite(value):
    return value == value and (value - value) == 0.0


def read_number(prompt, name):
    try:
        value = float(input(prompt))
    except (ValueError, TypeError, OverflowError):
        print("ERROR: invalid number for", name)
        return None

    if not is_finite(value):
        print("ERROR: value must be finite:", name)
        return None
    return value


def run():
    print("FX-CG50 MATH CHECK")
    x = read_number("Enter x (mm): ", "x")
    if x is None:
        return

    y = read_number("Enter y (mm): ", "y")
    if y is None:
        return

    if x <= 0 or y <= 0:
        print("ERROR: values must be positive")
        return

    area = x * y
    diag = math.sqrt(x*x + y*y)
    sine30 = math.sin(math.pi / 6.0)

    if not is_finite(area) or not is_finite(diag):
        print("ERROR: result out of numeric range")
        return

    print("Area =", area, "mm2")
    print("Diagonal =", diag, "mm")
    print("sin(30deg) =", sine30)


if __name__ == "__main__":
    run()
