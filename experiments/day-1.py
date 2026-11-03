def is_inside(maze, row, col):

    if row < 0 or row >= len(maze):
        return False

    if col < 0 or col >= len(maze[0]):
        return False

    return True

def is_walkable(maze, row, col):

    if not is_inside(maze, row, col):
        return False

    if maze[row][col] == '#':
        return False

    return True

def get_neighbors(maze,position):
    neighbors = []
    directions = [
        (-1,0) , #up
        (1,0) , #down
        (0,1) , #right
        (0,-1) #left)
    ]

    row , col = position
    for dr , dc in directions:
        new_row = row + dr
        new_col = col + dc
        if is_walkable(maze,new_row,new_col):
            neighbors.append((new_row,new_col))

    return neighbors

maze = [
    ['S', '.', '.', '#', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', 'E']
]

"""for i in maze:
    print(" ".join(i))"""


rows = len(maze)
cols = len(maze[0])

print("Rows:", rows)
print("Columns:", cols)

directions = [
    (-1, 0),  # Up
    (1, 0),   # Down
    (0, -1),  # Left
    (0, 1)    # Right
]

position = (3,4)

print(is_walkable(maze, 2, 2))  # True
print(is_walkable(maze, 0, 3))  # False
print(is_walkable(maze, -1, 2)) # False

print(get_neighbors(maze, position))  # [(1, 2), (3, 2), (2, 1), (2, 3)]