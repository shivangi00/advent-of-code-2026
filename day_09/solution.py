"""
Advent of Code 2026: Day 9 puzzle - Peacful Parlor
Code Credits : https://github.com/fizbin/adventofcode/blob/main/aoc2026/aoc9.py
"""
GRID_SHAPES_BY_OBSTRUCTION = {3: "F", 6: "-", 12: "J", 9: "|", 5: "L", 10: "7"}
GRID_SHAPES_BY_TRACE = {(x ^ 15): y for (x, y) in GRID_SHAPES_BY_OBSTRUCTION.items()}
OBSTRUCTION_BY_CHAR = {"7": 10, "F": 3, "-": 6, "J": 12, "|": 9, "L": 5, "#": 15}
COST_BY_CHAR = {"7": 7, "F": 5, "-": 3, "J": 13, "|": 2, "L": 11, "#": 0, ".": 0}

DIRS = [
    (1, (0, -1)),
    (2, (-1, 0)),
    (4, (1, 0)),
    (8, (0, 1)),
]
OPP_DIR = {
    (0, -1): (0, 1),
    (0, 1): (0, -1),
    (-1, 0): (1, 0),
    (1, 0): (-1, 0),
}

NBS_BY_CHAR = {}


def init():
  for ch, obs in OBSTRUCTION_BY_CHAR.items():
    nbs = []
    for weight, (xo, yo) in DIRS:
      if (weight & obs) == 0:
        nbs.append((xo, yo))
    NBS_BY_CHAR[ch] = nbs


def parse_input(filename):
  with open(filename) as f:
    grid = [line.strip() for line in f if line.strip()]
    r_cnt = len(grid)
    c_cnt = len(grid[0])
  return grid, r_cnt, c_cnt


def build_padded_grid(data):
  raw_grid, _, _ = data
  grid = [["#"] + list(line) + ["#"] for line in raw_grid]
  width = len(grid[0])
  return [["#"] * width] + grid + [["#"] * width]


def neighbor_must_connect(ref, delta):
  """True if neighbor cell `ref` has an opening pointing back to us along `delta`."""
  if ref in (".", "#"):
    return False
  return OPP_DIR[delta] in NBS_BY_CHAR[ref]


def neighbor_forbids_connect(ref, delta):
  """True if neighbor cell `ref` cannot connect to us along `delta`."""
  if ref == "#":
    return True
  if ref == ".":
    return False
  return OPP_DIR[delta] not in NBS_BY_CHAR[ref]


def propagate_forced(grid):
  done = False
  while not done:
    done = True
    for x in range(1, len(grid) - 1):
      for y in range(1, len(grid[0]) - 1):
        if grid[x][y] == ".":
          obs_total = 0
          trace_total = 0
          for weight, (xo, yo) in DIRS:
            ref = grid[x + xo][y + yo]
            if ref == ".":
              continue
            obstructs = ((8 // weight) & OBSTRUCTION_BY_CHAR[ref]) != 0
            traces = not obstructs
            obs_total += int(obstructs) * weight
            trace_total += int(traces) * weight
          if obs_total in GRID_SHAPES_BY_OBSTRUCTION:
            grid[x][y] = GRID_SHAPES_BY_OBSTRUCTION[obs_total]
            done = False
          elif trace_total in GRID_SHAPES_BY_TRACE:
            grid[x][y] = GRID_SHAPES_BY_TRACE[trace_total]
            done = False


def compute_cost(grid):
  cost = 0
  for x, row in enumerate(grid):
    for y, ch in enumerate(row):
      cost += COST_BY_CHAR[ch] * (1 + (x - 1) + 1000 * (y - 1))
  return cost


def part1(data):
  grid = build_padded_grid(data)
  propagate_forced(grid)
  return compute_cost(grid)


def inc_dot(current):
  choices = [".", "-", "|", "L", "J", "7", "F"]
  nxt_idx = choices.index(current) + 1
  return choices[nxt_idx] if nxt_idx < len(choices) else None


def works_with_neighbors(grid, spot, ch):
  x, y = spot
  ch_openings = set(NBS_BY_CHAR[ch])
  for _, (xo, yo) in DIRS:
    ref = grid[x + xo][y + yo]
    has_opening = (xo, yo) in ch_openings
    if neighbor_must_connect(ref, (xo, yo)) and not has_opening:
      return False
    if neighbor_forbids_connect(ref, (xo, yo)) and has_opening:
      return False
  return True


def component_status(grid, start, total_non_wall):
  """Returns:
    - 'open': reaches at least one '.' cell
    - 'full_loop': closed component with no '.' and size == total_non_wall
    - 'premature_loop': closed component with no '.' and size < total_non_wall
    """
  visited = {start}
  queue = [start]
  while queue:
    x, y = queue.pop()
    ch = grid[x][y]
    if ch == ".":
      return "open"
    if ch == "#":
      return "premature_loop"
    for xo, yo in NBS_BY_CHAR[ch]:
      nb = (x + xo, y + yo)
      if nb not in visited:
        visited.add(nb)
        queue.append(nb)
  return "full_loop" if len(visited) == total_non_wall else "premature_loop"


def part2(data):
  grid = build_padded_grid(data)
  propagate_forced(grid)

  total_non_wall = sum(
      1
      for x in range(1, len(grid) - 1)
      for y in range(1, len(grid[0]) - 1)
      if grid[x][y] != "#"
  )

  dotspots = [
      (x, y)
      for x in range(1, len(grid) - 1)
      for y in range(1, len(grid[0]) - 1)
      if grid[x][y] == "."
  ]
  dotcount = len(dotspots)
  dotidx = 0

  while 0 <= dotidx < dotcount:
    dotspot = dotspots[dotidx]
    x, y = dotspot
    nxt_choice = inc_dot(grid[x][y])
    if nxt_choice is None:
      grid[x][y] = "."
      dotidx -= 1
      continue

    grid[x][y] = nxt_choice
    if not works_with_neighbors(grid, dotspot, nxt_choice):
      continue

    status = component_status(grid, dotspot, total_non_wall)
    if status == "premature_loop":
      continue

    dotidx += 1
    if dotidx == dotcount:
      if status == "full_loop":
        break
      dotidx -= 1

  return compute_cost(grid)


if __name__ == "__main__":
  init()
  data = parse_input("day_09/input.txt")
  print(part1(data))
  print(part2(data))