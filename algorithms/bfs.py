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
    parent = {}
    explored_order = []

    while queue:

        current = queue.popleft()
        explored_order.append(current)

        if current == end:
            return True, parent, explored_order, len(explored_order)

        for neighbor in get_neighbors(maze, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return False, parent, explored_order, len(explored_order)

def reconstruct_path(parent, start, end):

    path = []
    current = end

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)

    path.reverse()

    return path



if __name__ == "__main__":

    maze = [
        ["#", "#", "#", "#", "#"],
        ["#", "S", ".", ".", "#"],
        ["#", ".", "#", ".", "#"],
        ["#", ".", ".", "E", "#"],
        ["#", "#", "#", "#", "#"]
    ]

    start = (1, 1)
    end = (3, 3)

    found, parent, explored_order, explored_count = bfs(
        maze, start, end
    )

    if found:
        path = reconstruct_path(parent, start, end)

        print("Path:", path)
        print("Path length:", len(path))
        print("Explored cells:", explored_count)
    else:
        print("No path found!")