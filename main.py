import pygame
from generation.random_dfs import generate_maze
from algorithms.bfs import bfs, reconstruct_path

#initialize pygame

pygame.init()
font = pygame.font.SysFont("Arial", 20)
clock = pygame.time.Clock()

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

    status = "Generating maze..."

    maze, generation_events = generate_maze(ROWS, COLS)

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

# set the width and height of the window

WIDTH = 1000
HEIGHT = 700
CONTROL_HEIGHT = 120
MAZE_HEIGHT = HEIGHT - CONTROL_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Maze LAB")

# Colours (RGB)
BACKGROUND = (25, 25, 25)
WALL = (40, 40, 40)
EMPTY = (230, 230, 230)
START = (0, 200, 80)
END = (220, 50, 50)


#generate maze

ROWS = 20
COLS = 20

maze, generation_events = generate_maze(ROWS, COLS)

display_maze = create_display_maze(maze)
event_index = 0
current_head = None

explored_order = []
path = []

explored_index = 0
path_index = 0

solving = False
solved = False

path_animation = False

status = "Generating Maze....."


generation_delay = 1
bfs_delay = 50
path_delay = 25

last_generation_time = 0
last_bfs_time = 0
last_path_time = 0

 # Start from the last step

def draw_slider(label, x, y, width, value, min_value, max_value):

    # Draw label
    text = font.render(label, True, (255, 255, 255))
    screen.blit(text, (x, y - 25))

    # Draw slider track
    pygame.draw.rect(
        screen,
        (100, 100, 100),
        (x, y, width, 6)
    )

    # Calculate knob position
    ratio = (max_value - value) / (max_value - min_value)
    knob_x = x + ratio * width

    # Draw knob
    pygame.draw.circle(
        screen,
        (0, 180, 255),
        (int(knob_x), y + 3),
        9
    )
def draw_button(text, x, y, width, height):

    pygame.draw.rect(
        screen,
        (70, 70, 70),
        (x, y, width, height),
        border_radius=8
    )

    button_text = font.render(text, True, (255, 255, 255))

    text_rect = button_text.get_rect(
        center=(x + width // 2, y + height // 2)
    )

    screen.blit(button_text, text_rect)
dragging_slider = None
running = True

while running:
    #handle events
    for event in pygame.event.get():

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = event.pos

            if MAZE_HEIGHT + 26 <= mouse_y <= MAZE_HEIGHT + 44:

                if 100 <= mouse_x <= 300:
                    dragging_slider = "generation"
                elif 400 <= mouse_x <= 600:
                    dragging_slider = "bfs"
                elif 700 <= mouse_x <= 900:
                    dragging_slider = "path"

            if (400 <= mouse_x <= 580 and
                MAZE_HEIGHT + 75 <= mouse_y <= MAZE_HEIGHT + 110

                ):
                while event_index < len(generation_events):
                    event_type , row , col = generation_events[event_index]


                    if event_type == "carve":
                        if display_maze[row][col] != 'S' and display_maze[row][col] != 'E':
                            display_maze[row][col] = '.'

                    elif event_type == "head":
                        if row is None:
                            current_head = None
                        else:
                            current_head = (row, col)

                    event_index += 1

                status = "Ready - Press ENTER to solve"

            if (600 <= mouse_x <= 780 and MAZE_HEIGHT + 75 <= mouse_y <= MAZE_HEIGHT + 110):
                if solving or path_animation:
                    for row, col in explored_order[explored_index:]:
                        if display_maze[row][col] not in ['S', 'E','P']:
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


        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                reset_maze()
            if event.key == pygame.K_r:
                reset_maze()

            if event.key == pygame.K_UP:
                ROWS += 2
                COLS += 2
                reset_maze()
            if event.key == pygame.K_DOWN:
                ROWS = max(2, ROWS - 2)
                COLS = max(2, COLS - 2)
                reset_maze()


            if event.key == pygame.K_RETURN and event_index == len(generation_events) and not solving:

                start = (1, 1)
                end = (len(maze) - 2, len(maze[0]) - 2)

                found, parent, explored_order, explored_count = bfs(
                 maze, start, end
                )

                if found:
                    path = reconstruct_path(parent, start, end)
                else:
                    path = []

                explored_index = 0
                path_index = 0

                solving = True
                solved = False

                status = "BFS Exploring..."


    rows = len(maze)
    cols = len(maze[0])

    cell_width = (WIDTH) // cols
    cell_height = (MAZE_HEIGHT) // rows

    if dragging_slider == "generation":

        mouse_x, mouse_y = pygame.mouse.get_pos()
        mouse_x = max(100, min(300, mouse_x))
        ratio = (mouse_x - 100) / 200
        generation_delay = int(300 - ratio * 290)
    
    elif dragging_slider == "bfs":

        mouse_x, mouse_y = pygame.mouse.get_pos()
        mouse_x = max(400, min(600, mouse_x))
        ratio = (mouse_x - 400) / 200
        bfs_delay = int(1000 - ratio * 990)

    elif dragging_slider == "path":

        mouse_x, mouse_y = pygame.mouse.get_pos()
        mouse_x = max(700, min(900, mouse_x))
        ratio = (mouse_x - 700) / 200
        path_delay = int(1000 - ratio * 990)

    current_time = pygame.time.get_ticks()

    if not solving and event_index < len(generation_events) and current_time - last_generation_time >= generation_delay:

        last_generation_time = current_time
        event = generation_events[event_index]
        event_type = event[0]
        row = event[1]
        col = event[2]

        if event_type == "carve":
            if display_maze[row][col] != 'S' and display_maze[row][col] != 'E':
                display_maze[row][col] = '.'

        elif event_type == "head":

            if row is None:
                current_head = None
            else:
                current_head = (row, col)

        event_index += 1



    if (
        event_index == len(generation_events)
        and not solving
        and not path_animation
        and not solved
    ):
        
        status = "Ready - Press ENTER to solve"





    if solving and current_time - last_bfs_time >= bfs_delay:

        last_bfs_time = current_time

        if explored_index < len(explored_order):

            row, col = explored_order[explored_index]

            if display_maze[row][col] not in ['S', 'E','P']:
                display_maze[row][col] = 'V'

            explored_index += 1

        else:
            path_animation = True
            solving = False
            last_path_time = current_time
            status = "Drawing Shortest Path..."

    if path_animation and not solving and path_index < len(path) and current_time - last_path_time >= path_delay:

        row, col = path[path_index]

        if display_maze[row][col] not in ['S', 'E']:
            display_maze[row][col] = 'P'

        path_index += 1

        last_path_time = current_time

        if path_animation and path_index == len(path):
            path_animation = False
            solved = True
            status = "Solved - Press SPACE to reset"






    #UPDATE DISPLAY
    screen.fill(BACKGROUND)

    for row in range(rows):
        for col in range(cols):
            cell = display_maze[row][col]

            if cell == '#':
                color = WALL
            elif cell == '.':
                color = EMPTY
            elif cell == 'S':
                color = START
            elif cell == "V":
                color = (255, 200, 50)
            elif cell == "P":
                color = (0, 0, 200)
            elif cell == 'E':
                color = END
            else:
                color = EMPTY

            X = col * cell_width
            Y = row * cell_height
            pygame.draw.rect(
                screen,
                color,
                (X, Y, cell_width , cell_height)
            )

    if current_head is not None:

        head_row, head_col = current_head

        # Convert logical coordinates to physical coordinates
        draw_row = 2 * head_row + 1
        draw_col = 2 * head_col + 1

        X = draw_col * cell_width
        Y = draw_row * cell_height

        pygame.draw.rect(
            screen,
            (0, 120, 255),
            (X, Y, cell_width, cell_height)
        )

    # Draw control panel
    pygame.draw.rect(
        screen,
        (10, 10, 10),
        (0, MAZE_HEIGHT, WIDTH, CONTROL_HEIGHT)
    )

    pygame.draw.rect(
        screen,
        (35,35,35),
        (0, MAZE_HEIGHT, WIDTH, CONTROL_HEIGHT),
    )


    status_text = font.render(status, True, (255, 255, 255))
    status_rect = status_text.get_rect(center=(WIDTH // 2, MAZE_HEIGHT + 60))

    screen.blit(status_text, status_rect)


    draw_slider(
        "DFS Generation Speed",
        100, MAZE_HEIGHT + 35,
        200, generation_delay, 1, 300
    )

    draw_slider(
        "BFS Exploration Speed",
        400, MAZE_HEIGHT + 35,
        200, bfs_delay, 1, 1000
    )

    draw_slider(
        "Path Animation Speed",
        700, MAZE_HEIGHT + 35,
        200, path_delay, 1, 1000
    )
    draw_button(
        "Skip Generation",
        400, MAZE_HEIGHT + 75,
        180, 35
    )
    draw_button(
        "Skip Solving",
        600, MAZE_HEIGHT + 75,
        180, 35
    )



    pygame.display.flip()
    clock.tick(100)

#quit pygame
pygame.quit()
