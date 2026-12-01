
import random

def generate_maze(rows, cols):

    height = 2 * rows + 1
    width = 2 * cols + 1

    maze = []

    for i in range(height):
        maze.append(["#"] * width)

    generation_events = []

    start = (0, 0)
    visited = {start}
    stack = [start]

    maze[1][1] = "."
    generation_events.append(("carve", 1, 1))
    generation_events.append(("head", 0, 0))

    while stack:
        current_row, current_col = stack[-1]

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1),
        ]

        random.shuffle(directions)

        unvisited_neighbors = []

        for dr, dc in directions:

            new_row = current_row + dr
            new_col = current_col + dc

            if (0 <= new_row < rows and
                0 <= new_col < cols and
                (new_row, new_col) not in visited):

                unvisited_neighbors.append((new_row, new_col))

        if unvisited_neighbors:

            next_row, next_col = random.choice(unvisited_neighbors)

            wall_row = current_row + next_row + 1
            wall_col = current_col + next_col + 1

            maze[wall_row][wall_col] = "."
            generation_events.append(("carve", wall_row, wall_col))

            maze[2 * next_row + 1][2 * next_col + 1] = "."
            generation_events.append(
                ("carve", 2 * next_row + 1, 2 * next_col + 1)
            )

            visited.add((next_row, next_col))
            stack.append((next_row, next_col))

            generation_events.append(("head", next_row, next_col))

        else:
            stack.pop()

            if stack:
                generation_events.append(
                    ("head", stack[-1][0], stack[-1][1])
                )
            else:
                generation_events.append(("head", None, None))

    maze[1][1] = 'S'
    maze[2 * rows - 1][2 * cols - 1] = 'E'

    return maze, generation_events


if __name__ == "__main__":

    rows = 15
    cols = 15

    maze, events = generate_maze(rows, cols)

    for row in maze:
        print(" ".join(row))

    print("\nFirst 20 generation events:")

    for event in events[:20]:
        print(event)

    print("\nTotal events:", len(events))
