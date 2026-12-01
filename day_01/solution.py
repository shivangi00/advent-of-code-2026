"""
Advent of Code 2026: Day 1 puzzle - Dusty Shed
parse_input: reads the IDs from input.txt
count_ids: counts how many times each ID appears
"""

def parse_input(filename):
    ids = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if line:
                ids.append(int(line))
    return ids

def count_ids(ids):
    # using a dictionary to keep track of the frequencies
    counts = {}
    for i in ids:
        counts[i] = counts.get(i, 0) + 1
    return counts

def sort_by_count(counts):
    # sort IDs from least common to most common
    return sorted(counts, key=lambda i: counts[i])

def puzzle1():
    ids = parse_input("day_01/input.txt")
    ranked = sort_by_count(count_ids(ids))
    # multiply the three most common IDs
    ans = ranked[-1] * ranked[-2] * ranked[-3]
    print(ans)

def puzzle2():
    ids = parse_input("day_01/input.txt")
    ranked = sort_by_count(count_ids(ids))
    # multiply the three least common IDs
    ans = ranked[0] * ranked[1] * ranked[2]
    print(ans)

if __name__ == "__main__":
    puzzle1()
    puzzle2()