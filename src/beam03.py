# Rectangular singly-reinforced section equilibrium demo.
# NOT a code-compliant reinforced-concrete design procedure.
# Units: b,d in mm; fc,fy in MPa; Mu in kN.m; As in mm2.
import math


def is_finite(value):
    return value == value and (value - value) == 0.0


def solve_beam_equilibrium(b, d, fc, fy, Mu):
    values = (b, d, fc, fy, Mu)
    for value in values:
        if not is_finite(value):
            raise ValueError("All inputs must be finite")
        if value <= 0:
            raise ValueError("All inputs must be positive")

    # Mu = As*fy*(d-a/2), a = As*fy/(0.85*fc*b)
    C = 0.85 * fc * b
    M = Mu * 1000000.0
    qa = fy * fy / (2.0 * C)
    qb = -fy * d
    qc = M

    if not is_finite(C) or not is_finite(M) or not is_finite(qa):
        raise ValueError("Input magnitude is outside numeric range")

    disc = qb*qb - 4.0*qa*qc
    if not is_finite(disc):
        raise ValueError("Numerical overflow while calculating discriminant")
    if disc < 0:
        raise ValueError("No real equilibrium solution")

    root1 = (-qb - math.sqrt(disc)) / (2.0 * qa)
    root2 = (-qb + math.sqrt(disc)) / (2.0 * qa)
    candidates = []
    if root1 > 0 and is_finite(root1):
        candidates.append(root1)
    if root2 > 0 and is_finite(root2):
        candidates.append(root2)
    if len(candidates) == 0:
        raise ValueError("No positive solution")

    As = min(candidates)
    a = As * fy / C
    Mn = As * fy * (d - a/2.0) / 1000000.0
    if not is_finite(As) or not is_finite(a) or not is_finite(Mn):
        raise ValueError("Numerical overflow while calculating results")
    return As, a, Mn


def read_number(prompt, name):
    try:
        value = float(input(prompt))
    except (ValueError, TypeError, OverflowError):
        raise ValueError("Invalid numeric input for " + name)
    if not is_finite(value):
        raise ValueError("Input must be finite: " + name)
    return value


def run():
    print("BEAM EQUILIBRIUM DEMO")
    print("NOT CODE DESIGN")

    try:
        b = read_number("b (mm): ", "b")
        d = read_number("d (mm): ", "d")
        fc = read_number("fc (MPa): ", "fc")
        fy = read_number("fy (MPa): ", "fy")
        Mu = read_number("Mu (kN.m): ", "Mu")

        As, a, Mn = solve_beam_equilibrium(b, d, fc, fy, Mu)
        print("As =", As, "mm2")
        print("a =", a, "mm")
        print("Mn =", Mn, "kN.m")
        print("Mn >= Mu:", Mn >= Mu)
        print("No code phi/min/max checks.")
    except (ValueError, ZeroDivisionError, OverflowError) as err:
        print("CALCULATION ERROR")
        print(err)


if __name__ == "__main__":
    run()
