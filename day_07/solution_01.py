"""
Advent of Code 2026: Day 7 puzzle - Lava Flows
Part 1: Find the location of shovel, naive solution using recursion and memoization
Adapted from https://github.com/dps/aoc/tree/main/2026
"""
from functools import cache

def parse_input(filename):
    map_data = {}    
    with open(filename) as f:
        data = [line.strip() for line in f]
    
    for line in data:
        src, instruction = line.split(" is ")
        map_data[src] = instruction

    return map_data

@cache
def find_shovel_coordinates(key):
    instruction = instructions[key]
    print(key, instruction)

    if "at" in instruction:
        return tuple(map(int, instruction.split("at ")[1].split(",")))
    elif "from" in instruction:
        cord, loc = instruction.split(" from ")
        dx, dy = map(int, cord.split(","))
        pt = find_shovel_coordinates(loc)
        return (pt[0] + dx, pt[1] + dy)
    elif "between" in instruction:
        loc1, loc2 = instruction.split("between ")[1].split(" and ")
        pt1 = find_shovel_coordinates(loc1)
        pt2 = find_shovel_coordinates(loc2)
        return ((pt1[0] + pt2[0]) // 2, (pt1[1] + pt2[1]) // 2)

if __name__ == "__main__":
    instructions = parse_input("day_07/input.txt")
    shovel_coordinates = find_shovel_coordinates("SHOVEL")
    print(f"Coordinates of the shovel: {shovel_coordinates}")