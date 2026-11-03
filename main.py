import pygame
from generation.random_dfs import generate_maze

#initialize pygame

pygame.init()

# set the width and height of the window

WIDTH = 1000
HEIGHT = 700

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

maze = generate_maze(ROWS, COLS)


running = True

while running:
    #handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                maze = generate_maze(ROWS, COLS)
            if event.key == pygame.K_r:
                maze = generate_maze(ROWS, COLS)
            
            if event.key == pygame.K_UP:
                ROWS += 2
                COLS += 2
                maze = generate_maze(ROWS, COLS)

            if event.key == pygame.K_DOWN:
                ROWS = max(2, ROWS - 2)
                COLS = max(2, COLS - 2)
                maze = generate_maze(ROWS, COLS)


    rows = len(maze)
    cols = len(maze[0])

    cell_width = (WIDTH) // cols
    cell_height = (HEIGHT) // rows


    #UPDATE DISPLAY
    screen.fill(BACKGROUND)

    for row in range(rows):
        for col in range(cols):
            cell = maze[row][col]

            if cell == '#':
                color = WALL
            elif cell == '.':
                color = EMPTY
            elif cell == 'S':
                color = START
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



    pygame.display.flip()

#quit pygame
pygame.quit()
