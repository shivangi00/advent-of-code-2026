"""
Advent of Code 2026: Day 7 puzzle - Lava Flows
Part 1: Find the location of the shovel
Part 2: Find X by solving every clue as one system of equations
Adapted from https://github.com/dps/aoc/tree/main/2026
"""
import sympy as sp


def parse_input(filename):
    clues = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            src, instruction = line.split(" is ", 1)
            clues.append((src, instruction))
    return clues


def build_equations(clues):
    xs, ys = {}, {}  # name -> sympy symbol, one per coordinate

    def X(name):
        if name not in xs:
            xs[name] = sp.Symbol(f"{name}_x")
        return xs[name]

    def Y(name):
        if name not in ys:
            ys[name] = sp.Symbol(f"{name}_y")
        return ys[name]

    xeqs, yeqs = [], []
    for key, instr in clues:
        if instr.startswith("at "):
            x, y = map(int, instr[len("at "):].split(","))
            xeqs.append(sp.Eq(X(key), x))
            yeqs.append(sp.Eq(Y(key), y))
        elif instr.startswith("between "):
            a, b = instr[len("between "):].split(" and ")
            xeqs.append(sp.Eq(2 * X(key), X(a) + X(b)))
            yeqs.append(sp.Eq(2 * Y(key), Y(a) + Y(b)))
        elif " from " in instr:
            offset, other = instr.split(" from ")
            dx, dy = map(int, offset.split(","))
            xeqs.append(sp.Eq(X(key), X(other) + dx))
            yeqs.append(sp.Eq(Y(key), Y(other) + dy))
        else:
            raise ValueError(f"Unrecognised clue: {key} is {instr}")
    return xs, ys, xeqs, yeqs


def solve_axis(eqs, symbols):
    result = sp.linsolve(eqs, list(symbols.values()))
    return dict(zip(symbols, next(iter(result))))


def solve(clues):
    xs, ys, xeqs, yeqs = build_equations(clues)
    xsol = solve_axis(xeqs, xs)
    ysol = solve_axis(yeqs, ys)
    return {name: (xsol[name], ysol[name]) for name in xs}


if __name__ == "__main__":
    clues = parse_input("day_07/input.txt")
    positions = solve(clues)

    for name in ("SHOVEL", "X"):
        x, y = positions[name]
        print(f"{name}: ({x}, {y})")