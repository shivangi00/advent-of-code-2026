"""
Advent of Code 2026: Day 8 puzzle - Word Pass
Part 1: Find the password
Part 2: Find the password with starting point more than a trillion thus, 
optimise by tracing the position backwards by searching the block 
number that contains the position
"""

import math

def parse_input(filename):
    with open(filename) as f:
        data = f.read().strip().split('\n')

    seed = data[0].split(': ')[1].strip()
    start = int(data[1].split(': ')[1].strip())
    length = int(data[2].split(': ')[1].strip())

    return (seed, start, length)

def search_password(seed, start, length):
    n = 1
    seed_length = len(seed)
    start += 100000000000000
    
    while seed_length < (start+ length):
        # get substring of seed starting from position n of size n, indexed 0 so n-1 to n+n-1
        substring = seed[n - 1 : n + n - 1]
        # reverse substring and append to seed
        seed += substring[::-1]
        seed_length = len(seed)
        n += 1

    password = seed[start - 1 : start - 1 + length]
    return password

def find_block_start(n, L0):
    return L0 + n * (n - 1) // 2 + 1

def search_password_02(seed, start, length):
    start += 100_000_000_000_000
    pos = start
    l0 = len(seed)
    password = ""
    
    for pos in range(start, start + length):
        p = pos

        while p > l0:
            # jump p back to the start of the block that contains p
            n = 1
            while find_block_start(n, l0) <= p:
                n += 1
            b = n - 1 # block number that contains p
            
            """ alternate approach to find the block number b that contains p
            Before block b, the appended blocks have lengths 
            1 + 2 + … + (b−1), which add up to b(b−1)/2 characters.
            """
            # q = p - l0 - 1 # counts how many appended characters come before p (0-based).
            # needed, largest b: b(b−1)/2 ≤ q -> 
            # quadratic inequality: b^2 - b - 2q ≤ 0 -> simplified it gives below formula:
            # b = (1 + math.isqrt(1 + 8 * q)) // 2
            k = p - find_block_start(b, l0)
            p = (2*b - 1) - k
            

        password += seed[p - 1]

    return password


if __name__ == "__main__":
    seed, start, length = parse_input("day_08/input.txt")
    password = search_password_02(seed, start, length)
    print(f"Password: {password}")
    