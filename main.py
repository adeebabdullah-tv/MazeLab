import pygame
import time

from core.algorithm_manager import (
    get_generator,
    get_solver,
    get_generator_names,
    get_solver_names
)

from algorithms.bfs import reconstruct_path

# initialize pygame
pygame.init()
font = pygame.font.SysFont("Arial", 20)
clock = pygame.time.Clock()

# set the width and height of the window
WIDTH = 1000
HEIGHT = 700
CONTROL_HEIGHT = 120
MAZE_HEIGHT = HEIGHT - CONTROL_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze LAB | M: Algorithm Menu")

# Colours (RGB)
BACKGROUND = (25, 25, 25)
WALL = (40, 40, 40)
EMPTY = (230, 230, 230)
START = (0, 200, 80)
END = (220, 50, 50)

selected_generator = "Randomized DFS"
selected_solver = "BFS"
screen_mode = "menu"

ROWS = 20
COLS = 20

generation_delay = 1
bfs_delay = 50
path_delay = 25

last_generation_time = 0
last_bfs_time = 0
last_path_time = 0

dragging_slider = None
running = True


def create_display_maze(maze):
    display = [["#" for _ in row] for row in maze]

    display[1][1] = 'S'
    display[-2][-2] = 'E'

    return display


def reset_maze():
    global maze, generation_events, display_maze
    global event_index, current_head
    global solving, solved, explored_order, path
    global explored_index, path_index
    global status
    global path_animation
    global explored_count, path_length, solve_time

    explored_count = 0
    path_length = 0
    solve_time = 0.0

    status = "Generating maze..."

    generator = get_generator(selected_generator)
    maze, generation_events = generator(ROWS, COLS)

    display_maze = create_display_maze(maze)

    event_index = 0
    current_head = None

    solving = False
    solved = False

    explored_order = []
    path = []

    explored_index = 0
    path_index = 0
    path_animation = False


def apply_generation_event(event):
    global current_head

    event_type, row, col = event[0], event[1], event[2]

    if event_type == "carve":
        if display_maze[row][col] not in ['S', 'E']:
            display_maze[row][col] = '.'

    elif event_type == "head":
        if row is None:
            current_head = None
        else:
            current_head = (row, col)


def draw_slider(label, x, y, width, value, min_value, max_value):

    # Draw label
    text = font.render(label, True, (255, 255, 255))
    screen.blit(text, (x, y - 25))

    # Draw slider track
    pygame.draw.rect(screen, (100, 100, 100), (x, y, width, 6))

    # Calculate knob position
    ratio = (max_value - value) / (max_value - min_value)
    knob_x = x + ratio * width

    # Draw knob
    pygame.draw.circle(screen, (0, 180, 255), (int(knob_x), y + 3), 9)


def draw_button(text, x, y, width, height):

    pygame.draw.rect(screen, (70, 70, 70), (x, y, width, height), border_radius=8)

    button_text = font.render(text, True, (255, 255, 255))
    text_rect = button_text.get_rect(center=(x + width // 2, y + height // 2))

    screen.blit(button_text, text_rect)


# ---------------- MENU ----------------

def get_menu_rect(index, total, y, width=220, height=55):
    gap = 20
    # shrink buttons if there are too many to fit on screen
    width = min(width, (WIDTH - 40 - (total - 1) * gap) // total)
    total_width = total * width + (total - 1) * gap
    start_x = (WIDTH - total_width) // 2

    return pygame.Rect(start_x + index * (width + gap), y, width, height)


def get_menu_layout():
    """Single source of truth for all menu positions."""
    generators = get_generator_names()
    solvers = get_solver_names()

    return {
        "rows_minus": pygame.Rect(230, 205, 40, 35),
        "rows_plus": pygame.Rect(430, 205, 40, 35),
        "cols_minus": pygame.Rect(530, 205, 40, 35),
        "cols_plus": pygame.Rect(730, 205, 40, 35),
        "generators": [(name, get_menu_rect(i, len(generators), 320))
                       for i, name in enumerate(generators)],
        "solvers": [(name, get_menu_rect(i, len(solvers), 440))
                    for i, name in enumerate(solvers)],
        "start": pygame.Rect(400, 555, 200, 60),
    }


def draw_menu_option(text, rect, selected):
    color = (35, 110, 180) if selected else (55, 55, 55)
    pygame.draw.rect(screen, color, rect, border_radius=10)

    border_color = (80, 180, 255) if selected else (100, 100, 100)
    pygame.draw.rect(screen, border_color, rect, 2, border_radius=10)

    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=rect.center))


def draw_selection_menu():
    screen.fill(BACKGROUND)
    layout = get_menu_layout()

    title_font = pygame.font.SysFont("Arial", 48, bold=True)
    heading_font = pygame.font.SysFont("Arial", 23, bold=True)
    small_font = pygame.font.SysFont("Arial", 17)

    def draw_centered(text, text_font, color, center):
        surface = text_font.render(text, True, color)
        screen.blit(surface, surface.get_rect(center=center))

    white = (255, 255, 255)
    mid_x = WIDTH // 2

    draw_centered("MAZE LAB", title_font, (0, 180, 255), (mid_x, 65))
    draw_centered("Algorithm Visualizer", font, (190, 190, 190), (mid_x, 110))
    draw_centered("SELECT MAZE DIMENSIONS", heading_font, white, (mid_x, 165))

    # Dimension controls: label is centered between its - and + buttons
    for label, prefix, value in [("ROWS", "rows", ROWS), ("COLUMNS", "cols", COLS)]:
        minus_rect = layout[prefix + "_minus"]
        plus_rect = layout[prefix + "_plus"]

        for rect, symbol in [(minus_rect, "-"), (plus_rect, "+")]:
            pygame.draw.rect(screen, (55, 65, 85), rect, border_radius=7)
            draw_centered(symbol, heading_font, white, rect.center)

        label_center = ((minus_rect.right + plus_rect.left) // 2, minus_rect.centery)
        draw_centered(f"{label}: {value}", heading_font, (0, 200, 255), label_center)

    draw_centered("SELECT MAZE GENERATION ALGORITHM", heading_font, white, (mid_x, 285))
    for name, rect in layout["generators"]:
        draw_menu_option(name, rect, name == selected_generator)

    draw_centered("SELECT PATHFINDING ALGORITHM", heading_font, white, (mid_x, 405))
    for name, rect in layout["solvers"]:
        draw_menu_option(name, rect, name == selected_solver)

    pygame.draw.rect(screen, (0, 150, 90), layout["start"], border_radius=12)
    draw_centered("START", heading_font, white, layout["start"].center)

    draw_centered("Configure your maze and algorithms, then start!",
                  small_font, (170, 170, 170), (mid_x, 650))


# ---------------- VISUALIZER ----------------

def draw_stats_panel():

    panel_width = 190
    panel_height = 115

    panel_x = WIDTH - panel_width - 15
    panel_y = 15

    # Panel background
    pygame.draw.rect(screen, (25, 25, 35),
                     (panel_x, panel_y, panel_width, panel_height),
                     border_radius=10)

    # Panel border
    pygame.draw.rect(screen, (80, 80, 100),
                     (panel_x, panel_y, panel_width, panel_height),
                     2, border_radius=10)

    title = font.render("SOLVER STATS", True, (100, 200, 255))
    screen.blit(title, (panel_x + 12, panel_y + 10))

    stats = [
        f"Algorithm: {selected_solver}",
        f"Explored: {explored_count}",
        f"Path Length: {path_length}",
        f"Time: {solve_time * 1000:.3f} ms"
    ]

    for i, stat in enumerate(stats):
        text = font.render(stat, True, (230, 230, 230))
        screen.blit(text, (panel_x + 12, panel_y + 38 + i * 18))


# creates the first maze and all the state variables
reset_maze()


# ---------------- MAIN LOOP ----------------

while running:

    # MENU SCREEN
    if screen_mode == "menu":

        draw_selection_menu()
        layout = get_menu_layout()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                if layout["rows_minus"].collidepoint(pos):
                    ROWS = max(5, ROWS - 5)
                elif layout["rows_plus"].collidepoint(pos):
                    ROWS = min(40, ROWS + 5)
                elif layout["cols_minus"].collidepoint(pos):
                    COLS = max(5, COLS - 5)
                elif layout["cols_plus"].collidepoint(pos):
                    COLS = min(40, COLS + 5)

                for name, rect in layout["generators"]:
                    if rect.collidepoint(pos):
                        selected_generator = name

                for name, rect in layout["solvers"]:
                    if rect.collidepoint(pos):
                        selected_solver = name

                if layout["start"].collidepoint(pos):
                    reset_maze()
                    screen_mode = "visualizer"

        pygame.display.flip()
        clock.tick(60)
        continue

    # VISUALIZER SCREEN
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            mouse_x, mouse_y = event.pos

            if MAZE_HEIGHT + 26 <= mouse_y <= MAZE_HEIGHT + 44:

                if 100 <= mouse_x <= 300:
                    dragging_slider = "generation"
                elif 400 <= mouse_x <= 600:
                    dragging_slider = "bfs"
                elif 700 <= mouse_x <= 900:
                    dragging_slider = "path"

            # Skip Generation
            if (400 <= mouse_x <= 580 and
                    MAZE_HEIGHT + 75 <= mouse_y <= MAZE_HEIGHT + 110 and
                    event_index < len(generation_events)):

                while event_index < len(generation_events):
                    apply_generation_event(generation_events[event_index])
                    event_index += 1

                status = "Ready - Press ENTER to solve"

            # Skip Solving
            if (600 <= mouse_x <= 780 and
                    MAZE_HEIGHT + 75 <= mouse_y <= MAZE_HEIGHT + 110):

                if solving or path_animation:
                    for row, col in explored_order[explored_index:]:
                        if display_maze[row][col] not in ['S', 'E', 'P']:
                            display_maze[row][col] = 'V'

                    for row, col in path:
                        if display_maze[row][col] not in ['S', 'E']:
                            display_maze[row][col] = 'P'

                    explored_index = len(explored_order)
                    path_index = len(path)

                    solving = False
                    path_animation = False
                    solved = True
                    status = "Solved - Press SPACE to reset"

        if event.type == pygame.MOUSEBUTTONUP:
            dragging_slider = None

        if event.type == pygame.KEYDOWN:

            if event.key in (pygame.K_SPACE, pygame.K_r):
                reset_maze()

            if event.key == pygame.K_UP:
                ROWS = min(70, ROWS + 2)
                COLS = min(70, COLS + 2)
                reset_maze()

            if event.key == pygame.K_DOWN:
                ROWS = max(5, ROWS - 2)
                COLS = max(5, COLS - 2)
                reset_maze()

            if (event.key == pygame.K_RETURN
                    and event_index == len(generation_events)
                    and not solving and not path_animation and not solved):

                start = (1, 1)
                end = (len(maze) - 2, len(maze[0]) - 2)

                solver = get_solver(selected_solver)

                solve_start_time = time.perf_counter()
                found, parent, explored_order, explored_count = solver(
                    maze, start, end
                )
                solve_time = time.perf_counter() - solve_start_time

                if found:
                    path = reconstruct_path(parent, start, end)
                    path_length = len(path) - 1
                else:
                    path = []
                    path_length = 0

                explored_index = 0
                path_index = 0

                solving = True
                solved = False

                status = f"{selected_solver} Exploring..."

            if event.key == pygame.K_m:
                dragging_slider = None
                screen_mode = "menu"

    rows = len(maze)
    cols = len(maze[0])

    cell_width = WIDTH // cols
    cell_height = MAZE_HEIGHT // rows

    if dragging_slider == "generation":
        mouse_x = max(100, min(300, pygame.mouse.get_pos()[0]))
        ratio = (mouse_x - 100) / 200
        generation_delay = int(300 - ratio * 299)

    elif dragging_slider == "bfs":
        mouse_x = max(400, min(600, pygame.mouse.get_pos()[0]))
        ratio = (mouse_x - 400) / 200
        bfs_delay = int(1000 - ratio * 999)

    elif dragging_slider == "path":
        mouse_x = max(700, min(900, pygame.mouse.get_pos()[0]))
        ratio = (mouse_x - 700) / 200
        path_delay = int(1000 - ratio * 999)

    current_time = pygame.time.get_ticks()

    # Generation animation
    if (not solving and event_index < len(generation_events)
            and current_time - last_generation_time >= generation_delay):

        last_generation_time = current_time
        apply_generation_event(generation_events[event_index])
        event_index += 1

    if (event_index == len(generation_events)
            and not solving
            and not path_animation
            and not solved):

        status = "Ready - Press ENTER to solve"

    # Exploration animation
    if solving and current_time - last_bfs_time >= bfs_delay:

        last_bfs_time = current_time

        if explored_index < len(explored_order):
            row, col = explored_order[explored_index]

            if display_maze[row][col] not in ['S', 'E', 'P']:
                display_maze[row][col] = 'V'

            explored_index += 1

        else:
            solving = False
            path_animation = len(path) > 0
            solved = not path_animation
            last_path_time = current_time
            status = ("Drawing Shortest Path..." if path_animation
                      else "No path found - Press SPACE to reset")

    # Path animation
    if (path_animation and path_index < len(path)
            and current_time - last_path_time >= path_delay):

        row, col = path[path_index]

        if display_maze[row][col] not in ['S', 'E']:
            display_maze[row][col] = 'P'

        path_index += 1
        last_path_time = current_time

        if path_index == len(path):
            path_animation = False
            solved = True
            status = "Solved - Press SPACE to reset"

    # UPDATE DISPLAY
    screen.fill(BACKGROUND)

    colors = {
        '#': WALL,
        '.': EMPTY,
        'S': START,
        'E': END,
        'V': (255, 200, 50),
        'P': (0, 0, 200),
    }

    for row in range(rows):
        for col in range(cols):
            color = colors.get(display_maze[row][col], EMPTY)

            pygame.draw.rect(
                screen,
                color,
                (col * cell_width, row * cell_height, cell_width, cell_height)
            )

    if current_head is not None:

        head_row, head_col = current_head

        # Convert logical coordinates to physical coordinates
        draw_row = 2 * head_row + 1
        draw_col = 2 * head_col + 1

        pygame.draw.rect(
            screen,
            (0, 120, 255),
            (draw_col * cell_width, draw_row * cell_height,
             cell_width, cell_height)
        )

    draw_stats_panel()

    # Draw maze dimensions
    dimension_text = font.render(f"Maze Size: {ROWS} x {COLS}", True, (0, 245, 0))
    screen.blit(dimension_text, (15, 550))

    # Draw control panel
    pygame.draw.rect(screen, (35, 35, 35), (0, MAZE_HEIGHT, WIDTH, CONTROL_HEIGHT))

    status_text = font.render(status, True, (255, 255, 255))
    screen.blit(status_text,
                status_text.get_rect(center=(WIDTH // 2, MAZE_HEIGHT + 60)))

    draw_slider("Generation Speed", 100, MAZE_HEIGHT + 35,
                200, generation_delay, 1, 300)
    draw_slider("Exploration Speed", 400, MAZE_HEIGHT + 35,
                200, bfs_delay, 1, 1000)
    draw_slider("Path Animation Speed", 700, MAZE_HEIGHT + 35,
                200, path_delay, 1, 1000)

    # Keyboard help (bottom left)
    help_lines = [
        "UP / DOWN: increase / decrease maze size",
        "M: main menu"
    ]
    for i, line in enumerate(help_lines):
        help_text = font.render(line, True, (170, 170, 170))
        screen.blit(help_text, (15, MAZE_HEIGHT + 68 + i * 24))

    draw_button("Skip Generation", 400, MAZE_HEIGHT + 75, 180, 35)
    draw_button("Skip Solving", 600, MAZE_HEIGHT + 75, 180, 35)

    pygame.display.flip()
    clock.tick(100)

# quit pygame
pygame.quit()