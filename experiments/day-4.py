from collections import deque

import time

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

    explored = 0

    while queue:
        current = queue.popleft()

        explored += 1

        if current == end:
            return True , parent , explored

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return False , parent , explored


def dfs(maze, start, end):

    stack = [start]
    visited = {start}
    parent = {}

    explored = 0

    while stack:

        current = stack.pop()

        explored += 1

        if current == end:
            return True, parent, explored

        for neighbor in get_neighbors(maze, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return False, parent, explored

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
    ['S', '.', '.', '.', '#'],
    ['#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '.'],
    ['.', '.', '.', '.', 'E']
]

start = (0, 0)
end = (4, 4)

start_time = time.perf_counter()

found_bfs, parent_bfs, explored_bfs = bfs(maze, start, end)

bfs_time = time.perf_counter() - start_time

if found_bfs:
    path_bfs = reconstruct_path(start, end, parent_bfs)
else:
    path_bfs = []


start_time = time.perf_counter()

found_dfs, parent_dfs, explored_dfs = dfs(maze, start, end)

dfs_time = time.perf_counter() - start_time

if found_dfs:
    path_dfs = reconstruct_path(start, end, parent_dfs)
else:
    path_dfs = []


print("\n------ MAZE LAB RESULTS ------")

print("\nDFS")
print("Path:", path_dfs)
print("Path length:", len(path_dfs) - 1 if path_dfs else 0)
print("Cells explored:", explored_dfs)
print("Execution time:", dfs_time)

print("\nBFS")
print("Path:", path_bfs)
print("Path length:", len(path_bfs) - 1 if path_bfs else 0)
print("Cells explored:", explored_bfs)
print("Execution time:", bfs_time)

