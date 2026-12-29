import heapq
import time
from typing import Callable


def heuristic(a: tuple[int, int], b: tuple[int, int]) -> float:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def plan_path(
    grid: list[list[int]],
    start: tuple[int, int],
    goal: tuple[int, int],
    algorithm: str = "astar",
) -> dict:
    rows, cols = len(grid), len(grid[0])
    t0 = time.perf_counter()

    frontier: list[tuple[float, tuple[int, int]]] = [(0.0, start)]
    came_from: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    cost_so_far: dict[tuple[int, int], float] = {start: 0.0}
    visited_order: list[tuple[int, int]] = []

    use_heuristic: Callable[[tuple[int, int], tuple[int, int]], float] = (
        heuristic if algorithm == "astar" else lambda _a, _b: 0.0
    )

    while frontier:
        _, current = heapq.heappop(frontier)
        visited_order.append(current)

        if current == goal:
            break

        r, c = current
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            nxt = (nr, nc)
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == 1:
                continue

            new_cost = cost_so_far[current] + 1.0
            if nxt not in cost_so_far or new_cost < cost_so_far[nxt]:
                cost_so_far[nxt] = new_cost
                priority = new_cost + use_heuristic(nxt, goal)
                heapq.heappush(frontier, (priority, nxt))
                came_from[nxt] = current

    path: list[tuple[int, int]] = []
    if goal in came_from:
        cur: tuple[int, int] | None = goal
        while cur is not None:
            path.append(cur)
            cur = came_from[cur]
        path.reverse()

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    return {
        "path": path,
        "visited": visited_order,
        "nodes": len(visited_order),
        "path_len": len(path),
        "time_ms": elapsed_ms,
    }
