"""
Advent of Code 2026: Day 3 puzzle - Foggy Forest
parse_input: parses input data from input.txt file
count_trees: counts the number of trees that form the corners of a square in a grid-aligned manner
count_trees_rotated: counts the number of trees that form the corners of a square in any rotation
get_set_of_trees: returns a set of (row, col) pairs where the value is '#' i.e. a tree in grid
"""

import itertools

def parse_input(filename):
    with open(filename) as f:
        grid = [line.strip() for line in f if line.strip()]
        R = len(grid)
        C = len(grid[0])
    return grid, R, C

def get_set_of_trees(grid, R, C):
    """
    iterate the matrix to save all the (row, col) pairs with value '#' in a set
    """
    set_of_trees = set()
    for r in range(R):
        for c in range(C):
            if grid[r][c] == '#':
                set_of_trees.add((r, c))
    return set_of_trees

def count_trees(grid, R, C):
    """
    count the number of times that four trees occur exactly 
    at the four corners of a grid-aligned square.
    """
    count = 0
    set_of_trees = get_set_of_trees(grid, R, C)
    
    # convert the set into a row : [columns] dictionary
    row_dict = {}
    for r, c in set_of_trees:
        if r not in row_dict:
            row_dict[r] = []
        row_dict[r].append(c)

    # iterate the row_dict to find all the squares with corners as trees
    for k in row_dict: # eg row 1: has trees at columns 1, 2, 5
        if len(row_dict[k]) < 2:
            continue
        row_dict[k].sort() # ensures the cells are iterated in column order so no cell is repeated or compared to self
        for i in range(len(row_dict[k])): # i is the first column index of the grid containing '#' eg. i = 1
            for j in range(i + 1, len(row_dict[k])): # j is the second column index of the grid containing '#' eg. i = 2
                # now we check if (1,1) and (1, 2) are the top corners of a square
                # in next iteration we check if (1, 1) and (1, 5) are the top corners of a square
                r1, c1 = k, row_dict[k][i] 
                r2, c2 = k, row_dict[k][j]
                side = c2 - c1
                if (r1 + side, c1) in set_of_trees and (r2 + side, c2) in set_of_trees:
                    count += 1
    return count

def count_trees_rotated(grid, R, C):
    """ 
    count the number of squares at any rotation not just grid-aligned.
    """
    count = 0
    set_of_trees = get_set_of_trees(grid, R, C)
    # generate every pair of points from the set, not just pairs in the same row.
    pairs = itertools.combinations(set_of_trees, 2) # combinations returns all possible pairs of points from the set of trees exactly once
    for p1, p2 in pairs:
        r1, c1 = p1
        r2, c2 = p2
        # calculate the length of side of square as a vector from p1 to p2
        dr = r2 - r1
        dc = c2 - c1
        # turn the side 90 degrees to get the other two corners of the square
        # Check both turns (-dc, dr) and (dc, -dr)
        turn = (-dc, dr)
        # Calculate the other two corners of the square
        p3 = (r1 + turn[0], c1 + turn[1])
        p4 = (r2 + turn[0], c2 + turn[1])
        p5 = (r1 - turn[0], c1 - turn[1])
        p6 = (r2 - turn[0], c2 - turn[1])
        #if (r1 + dc, c1 - dr) in set_of_trees and (r2 + dc, c2 - dr) in set_of_trees:
        if p3 in set_of_trees and p4 in set_of_trees:
            count += 1
        if p5 in set_of_trees and p6 in set_of_trees:
            count += 1
    # every square is counted exactly 4 times, so divide final answer by 4
    return count // 4



if __name__ == "__main__":
    grid, R, C = parse_input("day_03/input.txt")
    count1 = count_trees(grid, R, C)
    count2 = count_trees_rotated(grid, R, C)

    print(count2)