"""Fastest maze shortest-path solver.

Reads the single file in /input (one or more mazes separated by a
blank line), writes one answer per maze to the matching file in
/output: the fewest 4-directional moves from S to E, or -1.

Two engines, picked per maze:
- Large, mostly-open grids: bit-parallel BFS. The whole grid is one
  Python int (one bit per cell, newline cells are wall bits that stop
  row wrap), so each BFS level is a handful of C-speed shifts/ands.
  A level cap guards winding mazes: past it we fall back to deque BFS
  rather than paying big-int shifts for tens of thousands of levels.
- Everything else: level-synchronous BFS over the raw bytes with a
  list as the queue and a bytearray visited map.
"""

import os

# '#' and '\n' become '0' (wall), every other byte becomes '1' (open),
# so int(translated, 2) is the open-cell bitmask of the whole maze.
_TABLE = bytes(48 if i in (35, 10) else 49 for i in range(256))


def _deque_bfs(m, width, start, goal):
    n = len(m)
    visited = bytearray(n)
    visited[start] = 1
    queue = [start]
    head = 0
    dist = 0
    while head < len(queue):
        level_end = len(queue)
        dist += 1
        while head < level_end:
            i = queue[head]
            head += 1
            j = i - 1
            if j >= 0 and not visited[j] and m[j] != 35 and m[j] != 10:
                if j == goal:
                    return dist
                visited[j] = 1
                queue.append(j)
            j = i + 1
            if j < n and not visited[j] and m[j] != 35 and m[j] != 10:
                if j == goal:
                    return dist
                visited[j] = 1
                queue.append(j)
            j = i - width
            if j >= 0 and not visited[j] and m[j] != 35 and m[j] != 10:
                if j == goal:
                    return dist
                visited[j] = 1
                queue.append(j)
            j = i + width
            if j < n and not visited[j] and m[j] != 35 and m[j] != 10:
                if j == goal:
                    return dist
                visited[j] = 1
                queue.append(j)
    return -1


def solve(m):
    if not m.endswith(b"\n"):
        m += b"\n"
    width = m.find(b"\n") + 1
    n = len(m)
    start = m.find(b"S")
    goal = m.find(b"E")
    open_cells = n - m.count(b"#") - n // width
    # Bit-parallel only pays off on large grids that are at least a
    # quarter open; sparse corridors are cheaper cell by cell.
    if n >= 20000 and open_cells * 4 >= n:
        mask = int(m.translate(_TABLE), 2)
        frontier = 1 << (n - 1 - start)
        target = 1 << (n - 1 - goal)
        dist = 0
        cap = max(1500, 30000000 // n)
        while frontier:
            if frontier & target:
                return dist
            # Removing each frontier from the mask marks it visited,
            # so the expansion needs no separate visited bitset.
            mask &= ~frontier
            frontier = (
                (frontier << 1)
                | (frontier >> 1)
                | (frontier << width)
                | (frontier >> width)
            ) & mask
            dist += 1
            if dist > cap:
                break
        else:
            return -1
        if not frontier:
            return -1
    return _deque_bfs(m, width, start, goal)


def main():
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    answers = [str(solve(maze)) for maze in data.split(b"\n\n") if maze]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
