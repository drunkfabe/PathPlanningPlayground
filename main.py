import pygame
from planners import plan_path

ROWS, COLS = 30, 30
CELL = 22
PANEL_H = 44
WIDTH, HEIGHT = COLS * CELL, ROWS * CELL + PANEL_H

COLORS = {
    "bg": (24, 26, 32),
    "grid": (42, 46, 56),
    "wall": (225, 228, 236),
    "visited": (56, 102, 156),
    "path": (64, 209, 143),
    "start": (72, 168, 255),
    "goal": (255, 107, 107),
    "text": (235, 238, 245),
}


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Path Planning Playground")
    font = pygame.font.SysFont("menlo", 14) or pygame.font.SysFont(None, 18)
    clock = pygame.time.Clock()

    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    start = (2, 2)
    goal = (ROWS - 3, COLS - 3)
    algorithm = "astar"
    result = plan_path(grid, start, goal, algorithm)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    algorithm = "dijkstra" if algorithm == "astar" else "astar"
                    result = plan_path(grid, start, goal, algorithm)
                elif event.key == pygame.K_c:
                    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                    result = plan_path(grid, start, goal, algorithm)

        mouse_buttons = pygame.mouse.get_pressed()
        if mouse_buttons[0] or mouse_buttons[2]:
            mx, my = pygame.mouse.get_pos()
            if my >= PANEL_H:
                r, c = (my - PANEL_H) // CELL, mx // CELL
                if (r, c) not in (start, goal):
                    grid[r][c] = 1 if mouse_buttons[0] else 0
                    result = plan_path(grid, start, goal, algorithm)

        screen.fill(COLORS["bg"])

        for cell in result["visited"]:
            pygame.draw.rect(
                screen, COLORS["visited"], (cell[1] * CELL, PANEL_H + cell[0] * CELL, CELL, CELL)
            )
        for cell in result["path"]:
            pygame.draw.rect(
                screen, COLORS["path"], (cell[1] * CELL, PANEL_H + cell[0] * CELL, CELL, CELL)
            )

        for r in range(ROWS):
            for c in range(COLS):
                rect = (c * CELL, PANEL_H + r * CELL, CELL, CELL)
                if grid[r][c] == 1:
                    pygame.draw.rect(screen, COLORS["wall"], rect)
                pygame.draw.rect(screen, COLORS["grid"], rect, 1)

        pygame.draw.rect(screen, COLORS["start"], (start[1] * CELL, PANEL_H + start[0] * CELL, CELL, CELL))
        pygame.draw.rect(screen, COLORS["goal"], (goal[1] * CELL, PANEL_H + goal[0] * CELL, CELL, CELL))

        info = (
            f"ALG: {algorithm.upper()} (SPACE) | C: clear | "
            f"nodes: {result['nodes']} | len: {result['path_len']} | {result['time_ms']:.2f} ms"
        )
        screen.blit(font.render(info, True, COLORS["text"]), (10, 13))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()