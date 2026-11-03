
maze = [
    ['S', '.', '.', '#', '.'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', 'E']
]


def is_inside(maze, row, col):

    if row < 0 or row >= len(maze):
        return False

    if col < 0 or col >= len(maze[0]):
        return False

    return True


def is_walkable(maze, row, col):

    if not is_inside(maze, row, col):
        return False

    return maze[row][col] != '#'


def get_neighbors(maze, position):

    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:

        new_row = row + dr
        new_col = col + dc

        if is_walkable(maze, new_row, new_col):
            neighbors.append((new_row, new_col))

    return neighbors


# Test our functions

print("Neighbors of (2, 2):")
print(get_neighbors(maze, (2, 2)))

print("\nNeighbors of (0, 0):")
print(get_neighbors(maze, (0, 0)))
