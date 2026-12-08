"""
Advent of Code 2026: Day 6 puzzle - Obscured Airfield
Part 1: Find the middle light
Part 2: Determine grid coordinates and transform to find light 2026's position
"""

import numpy as np
import networkx as nx

def parse_input(filename):
    edges = []
    with open(filename) as f:
        for line in f:
            if line.strip():
                parts = line.strip().split("-")
                source = int(parts[0].strip())
                targets = parts[1].strip().split(",")

                for ele in targets:
                    target = int(ele.strip())
                    edges.append((source, target))
    return edges

def find_middle(edges):
    """
    Part 1: Find the center vertex of the grid.
    """
    G = nx.Graph()
    G.add_edges_from(edges)

    # Identify corners (degree == 2)
    corners = [v for v in G.nodes() if G.degree(v) == 2]

    # Run single-source shortest path from each corner
    corner_distances = [nx.single_source_shortest_path_length(G, c) for c in corners]

    # Find the vertex with the smallest maximum distance to any corner
    min_max_dist = float('inf')
    candidates = []

    for v in G.nodes():
        max_dist = max(d.get(v, float('inf')) for d in corner_distances)
        
        if max_dist < min_max_dist:
            min_max_dist = max_dist
            candidates = [v]
        elif max_dist == min_max_dist:
            candidates.append(v)

    if len(candidates) == 1:
        return candidates[0]
    else:
        return min(candidates)

def solve_grid_lighting(edges, targets):
    """
    Part 2: Assign grid coordinates and find the transform to place light 2026.
    """
    G = nx.Graph()
    G.add_edges_from(edges)

    # 1. Identify the 4 corners
    corners = [v for v in G.nodes() if G.degree(v) == 2]

    # 2. Determine Grid Coordinates
    # Pick c0 as (0,0). Find c1 (adjacent along one axis) and c2 (adjacent along other).
    c0 = corners[0]
    
    # BFS from c0 to find distances to all other corners
    dists_c0 = nx.single_source_shortest_path_length(G, c0)
    
    # The opposite corner is the farthest one
    c_opposite = max(corners, key=lambda c: dists_c0[c])
    
    # The other two corners are at half the distance of the opposite corner
    half_dist = dists_c0[c_opposite] // 2
    other_corners = [c for c in corners if c != c0 and c != c_opposite and dists_c0[c] == half_dist]
    
    if len(other_corners) != 2:
        raise ValueError("Could not identify adjacent corners correctly")
        
    c1, c2 = other_corners
    
    # BFS from c1 and c2 to get distances for all nodes
    dists_c1 = nx.single_source_shortest_path_length(G, c1)
    dists_c2 = nx.single_source_shortest_path_length(G, c2)
    
    # L is the number of lights along one side
    # Distance from c0 to c1 is L-1
    L = dists_c0[c1] + 1
    
    # Calculate grid coordinates (x, y) for every node
    # c0 is at (0,0)
    # c1 is at (L-1, 0) -> along x-axis
    # c2 is at (0, L-1) -> along y-axis
    # For any node v:
    # d0 = dist(v, c0) = x + y
    # d1 = dist(v, c1) = (L-1-x) + y
    # Solving for x and y:
    # y = (d0 + d1 - (L - 1)) / 2
    # x = d0 - y
    
    grid_coords = {}
    for v in G.nodes():
        d0 = dists_c0[v]
        d1 = dists_c1[v]
        d2 = dists_c2[v]
        
        # Calculate y
        y = (d0 + d1 - (L - 1)) / 2
        x = d0 - y
        
        # Validate that x and y are integers and within bounds
        if not (x.is_integer() and y.is_integer()):
            # If c1/c2 assignment was swapped, try the other combination
            # But typically, the first BFS from c0 to find c1/c2 is robust if we just pick any two adjacent corners.
            # Let's verify consistency: d1 should be dist to (L-1, 0)
            # If we picked c2 as c1, then d1 would actually be dist to (0, L-1)
            # Let's check if swapping helps
            y_alt = (d0 + d2 - (L - 1)) / 2
            x_alt = d0 - y_alt
            
            if x_alt.is_integer() and y_alt.is_integer():
                x, y = x_alt, y_alt
            else:
                raise ValueError(f"Node {v} has non-integer coordinates. d0={d0}, d1={d1}, d2={d2}, L={L}")
                
        grid_coords[v] = (int(x), int(y))
        
    # 3. Find the Transform Matrix M
    # We need to map grid vectors to target vectors.
    # Lights 1, 2, 3 are given with target coordinates.
    
    if not all(i in grid_coords for i in [1, 2, 3]):
        raise ValueError("Lights 1, 2, or 3 not found in the grid")
        
    g1 = np.array(grid_coords[1], dtype=float)
    g2 = np.array(grid_coords[2], dtype=float)
    g3 = np.array(grid_coords[3], dtype=float)
    
    T1 = np.array(targets[1], dtype=float)
    T2 = np.array(targets[2], dtype=float)
    T3 = np.array(targets[3], dtype=float)
    
    # Vectors in grid space
    v_g1 = g2 - g1
    v_g2 = g3 - g1
    
    # Vectors in target space
    v_t1 = T2 - T1
    v_t2 = T3 - T1
    
    # We want M such that:
    # M * v_g1 = v_t1
    # M * v_g2 = v_t2
    # This is a system of 4 linear equations (2 for each vector) with 4 unknowns (2x2 matrix M).
    # M * [v_g1, v_g2] = [v_t1, v_t2]
    # M = [v_t1, v_t2] * [v_g1, v_g2]^-1
    
    G_mat = np.column_stack((v_g1, v_g2))
    T_mat = np.column_stack((v_t1, v_t2))
    
    try:
        M = np.dot(T_mat, np.linalg.inv(G_mat))
    except np.linalg.LinAlgError:
        raise ValueError("Grid vectors for lights 1, 2, 3 are linearly dependent (collinear). Check grid coordinates.")
        
    # 4. Place light 2026
    if 2026 not in grid_coords:
        raise ValueError("Light 2026 not found in the grid")
        
    g2026 = np.array(grid_coords[2026], dtype=float)
    
    # Position = T1 + M * (g2026 - g1)
    pos_2026 = T1 + np.dot(M, g2026 - g1)
    
    # Round to nearest integer
    pos_2026 = np.round(pos_2026)
    
    # Verification: Check lights 1, 2, 3
    check_1 = T1 + np.dot(M, g1 - g1)
    check_2 = T1 + np.dot(M, g2 - g1)
    check_3 = T1 + np.dot(M, g3 - g1)
    
    if not (np.allclose(check_1, T1) and np.allclose(check_2, T2) and np.allclose(check_3, T3)):
        print("Warning: Verification of lights 1, 2, 3 failed.")
        
    return {
        2026: tuple(pos_2026.astype(int)),
        "M": M,
        "grid_coords": grid_coords,
        "L": L
    }

if __name__ == "__main__":
    data = parse_input("day_06/input.txt")
    
    # Part 1
    middle = find_middle(data)
    print(middle)
    
    # Part 2
    targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    
    result = solve_grid_lighting(data, targets)
    print(result[2026])