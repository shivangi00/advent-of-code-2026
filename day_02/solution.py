"""
Advent of Code 2026: Day 2 puzzle - Fulminating Farmland

"""

def parse_input(filename):
    with open(filename) as f:
        program = f.read().strip()
        print(program)
    f.close()
    return program

# helper function to calculate distance between two waypoints
def calc_dist(curr, next):
    if curr == next:
        return len(waypoints_map)
    elif next < curr:
        return len(waypoints_map) - (curr - next)
    else:
        return next - curr

# solution for puzzle 1
def count_distance(program, waypoints_map):
    distance = 0

    curr = waypoints_map["r"]
    for i in range(len(program)):
        next = waypoints_map[program[i]]
        distance += calc_dist(curr, next)
        curr = next
    return distance

# solution for puzzle 2
def maximise_dist(program, waypoints_map):
    freq_map = {}
    for i in range(len(program)):
        if program[i] in freq_map:
            freq_map[program[i]] += 1
        else:
            freq_map[program[i]] = 1

    curr = "r"
    max_distance = 0
    for i in range(len(program)):
        # for the letters in freq_map with freq > 0, choose the one with the max distance from curr using greedy approach
        best_next = None
        max_dist = 0
        for letter in freq_map:
            if freq_map[letter] > 0:
                dist = calc_dist(waypoints_map[curr], waypoints_map[letter])
                if dist > max_dist:
                    max_dist = dist
                    best_next = letter
        # after loop ends, we have the best possible next letter, so we update curr, max_distance and freq_map
        next = best_next
        curr = next
        freq_map[next] -= 1
        max_distance += max_dist
    return max_distance

if __name__ == "__main__":
    program = parse_input("day_02/input.txt")
    waypoints_map = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    }

    distance = count_distance(program, waypoints_map)
    max_distance = maximise_dist(program, waypoints_map)
    print(f"Distance: {distance}")
    print(f"Max Distance: {max_distance}")
