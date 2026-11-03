from collections import deque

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

def bfs(maze, start, end):
    queue = deque([start])
    visited = {start}
    parent ={}

    while queue:
        current = queue.popleft()
        if current == end:
            return True , parent

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return False , parent

def reconstruct_path(start, end, parent):
    if start == end:
        return[start]

    if end not in parent:
        return []


    path = []
    current = end
    while current != start:
        path.append(current)
        current = parent[current]
    path.append(start)
    path.reverse()
    return path



maze = [
    ['S', '.', '.', '#', 'E'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', '#']
]


start = (0, 0)  # Starting position (row, col)
end = (0, 4)    # Ending position (row, col)

found, parent = bfs(maze, start, end)

if found:
    path = reconstruct_path(start, end, parent)
    print("Path found!")
    print("Path:", path)
    print("Number of steps:", len(path) - 1)
else:
    print("No path exists.")