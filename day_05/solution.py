"""
Advent of Code 2026: Day 5 puzzle - Rhythmic Factory
parse_input: parses input data from input.txt file
generate_all_sequences: generates all possible sequences of at most max_len button presses
decode_sequence: decodes a button sequence into a displayed value
find_numbers: finds all distinct numbers that can be displayed with at most max_len button presses
find_numbers_02: finds all distinct numbers that can be displayed with any number of button presses
"""


from collections import deque
import re


def parse_input(filename):
    data = []
    with open(filename) as f:
        for line in f:
            if line.strip():
                data.append(line.strip().split(" "))
    return data

def generate_all_sequences(data, max_len):
    results = []
    def dfs(prefix):
        if prefix:
            results.append("".join(map(str, prefix)))
        if len(prefix) == max_len:
            return
        for ele in data:
            prefix.append(ele)
            dfs(prefix)
            prefix.pop()
    dfs([])
    return results

def decode_sequence(seq):
    btn = re.findall(r'\[([^\]]*)\]', seq)
    d = "0"                                   # screen starts at 0
    for b in btn:
        display = d
        if b.isdigit():                             # append (replace a lone 0)
            display = b if display == "0" else display + b
        elif m := re.fullmatch(r'(\d+)->(\d+)', b): # replace digits
            display = display.replace(m.group(1), m.group(2))
        elif m := re.fullmatch(r'\*(\d+)', b):      # multiply
            display = str(int(display) * int(m.group(1)))
        elif m := re.fullmatch(r'/(\d+)', b):       # divide, rounded down
            display = str(int(display) // int(m.group(1)))
        elif b == 'oct':                            # to octal
            display = oct(int(display))[2:]
        elif b == 'bksp':                           # backspace, never empty
            display = display[:-1] or "0"
        
        if len(display) <= 4:  # display can only show 4 digits
            d = display
    return d

def find_numbers(data, max_len):
    distinct_nums = set()
    for seq in generate_all_sequences(data, max_len):
        distinct_nums.add(int(decode_sequence(seq)))
    return sum(distinct_nums)


def find_numbers_02(data):
    seen = {"0": ""}           # screen value -> a button sequence that reaches it
    queue = deque(["0"])
    while queue:
        d = queue.popleft()
        for b in data:
            seq = seen[d] + b                  # known path to d, plus one more button
            new = decode_sequence(seq)
            if new not in seen:                # only explore new screen values
                seen[new] = seq
                queue.append(new)
    return sum(int(x) for x in seen)

if __name__ == "__main__":
    data = parse_input("day_05/input.txt")
    print(find_numbers(data[0], 3))
    print(find_numbers_02(data[0]))
