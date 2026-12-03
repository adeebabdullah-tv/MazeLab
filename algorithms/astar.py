import heapq


def is_inside(maze, row, col):
    return (
        0 <= row < len(maze)
        and 0 <= col < len(maze[0])
    )


def is_walkable(maze, row, col):
    if not is_inside(maze, row, col):
        return False

    return maze[row][col] != "#"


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


def heuristic(position, goal):
    """
    Manhattan distance between two positions.
    """
    row, col = position
    goal_row, goal_col = goal

    return abs(row - goal_row) + abs(col - goal_col)


def astar(maze, start, end):
    # Priority queue:
    # (f_score, counter, position)
    open_set = []

    counter = 0

    heapq.heappush(
        open_set,
        (0, counter, start)
    )

    # Cost from start to each cell
    g_score = {
        start: 0
    }

    # Used to reconstruct the final path
    parent = {}

    # Cells explored by A*
    explored_order = []

    # Prevent processing the same cell unnecessarily
    closed_set = set()

    while open_set:

        _, _, current = heapq.heappop(open_set)

        if current in closed_set:
            continue

        closed_set.add(current)

        explored_order.append(current)

        # Goal reached
        if current == end:
            return (
                True,
                parent,
                explored_order,
                len(explored_order)
            )

        for neighbor in get_neighbors(maze, current):

            if neighbor in closed_set:
                continue

            tentative_g = g_score[current] + 1

            if (
                neighbor not in g_score
                or tentative_g < g_score[neighbor]
            ):
                parent[neighbor] = current

                g_score[neighbor] = tentative_g

                f_score = (
                    tentative_g
                    + heuristic(neighbor, end)
                )

                counter += 1

                heapq.heappush(
                    open_set,
                    (
                        f_score,
                        counter,
                        neighbor
                    )
                )

    return (
        False,
        parent,
        explored_order,
        len(explored_order)
    )