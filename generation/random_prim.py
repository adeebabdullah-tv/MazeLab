import random


def generate_maze(rows, cols):

    # Physical maze dimensions
    height = 2 * rows + 1
    width = 2 * cols + 1

    # Start with completely closed maze
    maze = [
        ["#" for _ in range(width)]
        for _ in range(height)
    ]

    # Events used by the visualizer
    generation_events = []

    # Track visited logical cells
    visited = set()

    # Frontier contains walls between visited and unvisited cells
    frontier = []

    def physical_position(logical_row, logical_col):
        return (
            2 * logical_row + 1,
            2 * logical_col + 1
        )

    def add_frontier(logical_row, logical_col):

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        for dr, dc in directions:

            nr = logical_row + dr
            nc = logical_col + dc

            if (
                0 <= nr < rows
                and 0 <= nc < cols
                and (nr, nc) not in visited
            ):
                frontier.append(
                    (
                        logical_row,
                        logical_col,
                        nr,
                        nc
                    )
                )

    # Start from the top-left cell
    start = (0, 0)

    visited.add(start)

    sr, sc = physical_position(0, 0)

    maze[sr][sc] = "."

    generation_events.append(
        ("head", 0, 0)
    )

    add_frontier(0, 0)

    # Prim's algorithm
    while frontier:

        # Pick a random frontier wall
        index = random.randrange(len(frontier))

        r1, c1, r2, c2 = frontier.pop(index)

        # Ignore if destination was already visited
        if (r2, c2) in visited:
            continue

        # Physical coordinates
        cell1_r, cell1_c = physical_position(r1, c1)
        cell2_r, cell2_c = physical_position(r2, c2)

        wall_r = (cell1_r + cell2_r) // 2
        wall_c = (cell1_c + cell2_c) // 2

        # Carve the wall
        maze[wall_r][wall_c] = "."

        generation_events.append(
            ("carve", wall_r, wall_c)
        )

        # Visit the new cell
        visited.add((r2, c2))

        maze[cell2_r][cell2_c] = "."

        generation_events.append(
            ("carve", cell2_r, cell2_c)
        )

        # Move carving head
        generation_events.append(
            ("head", r2, c2)
        )

        # Add new frontier walls
        add_frontier(r2, c2)

    # Remove carving head
    generation_events.append(
        ("head", None, None)
    )

    return maze, generation_events