import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from generation.random_dfs import generate_maze



from generation.random_dfs import generate_maze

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
    explored_order = []

    explored = 0

    while queue:
        current = queue.popleft()
        explored_order.append(current)

        explored += 1

        if current == end:
            return True , parent , explored

        for neighbor in get_neighbors(maze, current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return False , parent , explored , explored_order


def dfs(maze, start, end):

    stack = [start]
    visited = {start}
    parent = {}
    explored_order = []

    explored = 0

    while stack:

        current = stack.pop()
        explored_order.append(current)

        explored += 1

        if current == end:
            return True, parent, explored

        for neighbor in get_neighbors(maze, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return False, parent, explored ,explored_order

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


maze = generate_maze(15,15)

for row in maze:
    print(" ".join(row))


start = (1,1)
end = (29,29)

found , parent , explored = bfs(maze,start,end)


if found:

    path = reconstruct_path(start , end , parent)

    print("\nPath found!")
    print("Path length:", len(path) - 1)
    print("Cells explored:", explored)

else:

    print("\nNo path found!")


print()
print()
print()

for i in path:
    maze[i[0]][i[1]] = '@'

for i in range(len(maze)):
    for j in range(len(maze[0])):
        if maze[i][j] == ".":
            maze[i][j] = " "

for i in maze:
    print(" ".join(i))