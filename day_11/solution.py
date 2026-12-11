"""
Advent of Code Day 11 puzzle - Sprawling Warehouse
"""

def parse_input(filename):
    with open(filename) as f:
        return [line.strip() for line in f.readlines() if line.strip()]


def perform_operation(acc, operator, a, b):
    if operator == "+":
        return acc + b
    if operator == "-":
        return a - acc
    raise ValueError(f"Unsupported operator: {operator}")


def invert_operation(rng, operator, a, b):
    lo, hi = rng
    if operator == "+":
        # Forward: out = prev + b  =>  prev = out - b
        return (lo - b, hi - b)
    if operator == "-":
        # Forward: out = a - prev  =>  prev = a - out (reverses bounds)
        return (a - hi, a - lo)
    

def merge_ranges(ranges):
    if not ranges:
        return []
    sorted_ranges = sorted(ranges)
    merged = [sorted_ranges[0]]
    for lo, hi in sorted_ranges[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged


def perform_instructions(instructions):
    """
    Initialize the accumulator to the item number of the item, 2026.
    Then, execute each instruction from top to bottom.
    Afterward, the accumulator will contain the ID of the location where that item is stored.
    """
    acc = 2026
    for instruction in instructions:
        parts = instruction.split()
        a = int(parts[2]) if parts[2] != "acc" else None
        operator = parts[3]
        b = int(parts[4]) if parts[4] != "acc" else None

        if len(parts[2:]) == 7:
            conditional_op = parts[7]
            c = int(parts[8])
            if conditional_op == "<" and acc < c:
                acc = perform_operation(acc, operator, a, b)
            elif conditional_op == ">" and acc > c:
                acc = perform_operation(acc, operator, a, b)
        elif len(parts[2:]) == 3:
            acc = perform_operation(acc, operator, a, b)

        print(f"Instruction: {instruction}, Accumulator: {acc}")
    return acc


def perform_instructions_backwards(instructions):
    """
    Traverse instructions backwards from acc = 2026 to find every starting
    accumulator value that produces 2026 after all instructions run.
    """
    ranges = [(2026, 2026)]
    for instruction in reversed(instructions):
        parts = instruction.split()
        a = int(parts[2]) if parts[2] != "acc" else None
        operator = parts[3]
        b = int(parts[4]) if parts[4] != "acc" else None

        if len(parts[2:]) == 3:
            ranges = [invert_operation(rng, operator, a, b) for rng in ranges]
            continue

        conditional_op = parts[7]
        c = int(parts[8])
        new_ranges = []

        for lo, hi in ranges:
            pre_lo, pre_hi = invert_operation((lo, hi), operator, a, b)
            if conditional_op == "<":
                # Unchanged branch requires pre-value >= c (output == pre-value)
                if hi >= c:
                    new_ranges.append((max(lo, c), hi))
                # Taken branch requires pre-value < c (pre-value = inv(out))
                if pre_lo < c:
                    new_ranges.append((pre_lo, min(pre_hi, c - 1)))
            elif conditional_op == ">":
                # Unchanged branch requires pre-value <= c (output == pre-value)
                if lo <= c:
                    new_ranges.append((lo, min(hi, c)))
                # Taken branch requires pre-value > c (pre-value = inv(out))
                if pre_hi > c:
                    new_ranges.append((max(pre_lo, c + 1), pre_hi))
            else:
                raise ValueError(f"Unsupported conditional operator: {conditional_op}")

        ranges = merge_ranges(new_ranges)

    return sum(hi - lo + 1 for lo, hi in ranges)


if __name__ == "__main__":
    instructions = parse_input("day_11/input.txt")
    acc = perform_instructions(instructions)
    count = perform_instructions_backwards(instructions)
    print(f"Part 1: {acc}")
    print(f"Count of location IDs that produce item number 2026: {count}")