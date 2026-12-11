"""
Advent of Code Day 10 puzzle - Icy Expanse
"""

from collections import deque
import heapq

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # up, down, left, right


def parse_input(filename):
    with open(filename) as f:
        # split the grids by \n
        grids = [grid.strip().splitlines() for grid in f.read().strip().split("\n\n")]
    return grids

def find_target(grid, target):
    loc = []
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == target:
                loc.append((r, c))
    return loc

def shortest_path(grid, start):
    R = len(grid)
    C = len(grid[0])
    
    # visited array
    visited = [[-1] * C for _ in range(R)]
    visited[start[0]][start[1]] = 0

    # queue for BFS
    queue = deque([start])

    while queue:
        curr_row, curr_col = queue.popleft()
        for d_row, d_col in DIRS:
            next_row, next_col = curr_row + d_row, curr_col + d_col
            # check cel bounds in grid
            if 0 <= next_row < R and 0 <= next_col < C:
                # check if cell is not a wall and not visited
                if grid[next_row][next_col] != "#" and visited[next_row][next_col] == -1:
                    visited[next_row][next_col] = visited[curr_row][curr_col] + 1
                    queue.append((next_row, next_col))
    return visited

def robot_goal_pairs(grid):
    """Match each '@' robot to its single reachable 'S' goal using `shortest_path`."""
    robots = find_target(grid, "@")
    all_goals = find_target(grid, "S")
    robot_goal_pairs = []

    for robot in robots:
        visited = shortest_path(grid, robot)
        reachable_goals = [
            (gr, gc, visited[gr][gc]) for gr, gc in all_goals if visited[gr][gc] != -1
        ]
        assert len(reachable_goals) == 1, f"Robot {robot} has goals: {reachable_goals}"
        gr, gc, steps = reachable_goals[0]
        robot_goal_pairs.append((robot, (gr, gc), steps))
    return robot_goal_pairs

def a_star_simultaneous(grid, start_positions, goal_positions):
    """A* search moving all robots simultaneously until every robot hits its goal."""
    R, C = len(grid), len(grid[0])
    start_state = tuple(start_positions)
    goal_state = tuple(goal_positions)

    if start_state == goal_state:
        return 0

    # Reuse `shortest_path` from each goal to build admissible solo distance tables
    goal_dist_maps = [shortest_path(grid, goal) for goal in goal_positions]

    def heuristic(state):
        max_steps = 0
        for i, (r, c) in enumerate(state):
            d = goal_dist_maps[i][r][c]
            if d == -1:
                return float("inf")
            if d > max_steps:
                max_steps = d
        return max_steps

    open_heap = [(heuristic(start_state), 0, start_state)]
    g_score = {start_state: 0}

    while open_heap:
        _, g, state = heapq.heappop(open_heap)

        if state == goal_state:
            return g

        if g > g_score.get(state, float("inf")):
            continue

        for dr, dc in DIRS:
            next_positions = []
            moved = False

            for r, c in state:
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != "#":
                    next_positions.append((nr, nc))
                    moved = True
                else:
                    next_positions.append((r, c))

            if not moved:
                continue

            next_state = tuple(next_positions)
            tentative_g = g + 1

            if tentative_g < g_score.get(next_state, float("inf")):
                h = heuristic(next_state)
                if h != float("inf"):
                    g_score[next_state] = tentative_g
                    heapq.heappush(open_heap, (tentative_g + h, tentative_g, next_state))

    return -1

def puzzle1(grid):
    return sum(steps for _, _, steps in robot_goal_pairs(grid))

def puzzle2(grid):
    pairs = robot_goal_pairs(grid)
    starts = [robot for robot, _, _ in pairs]
    goals = [goal for _, goal, _ in pairs]
    return a_star_simultaneous(grid, starts, goals)

def solve(grids, puzzle):
    ans = 1
    for grid in grids:
        ans *= puzzle(grid)
    return ans

if __name__ == "__main__":
    grids = parse_input("day_10/input.txt")
    print(solve(grids, puzzle1))
    print(solve(grids, puzzle2))