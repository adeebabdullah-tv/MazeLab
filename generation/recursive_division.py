import random


def generate_maze(rows, cols):

    height = 2 * rows + 1
    width = 2 * cols + 1

    # Start with a completely closed maze.
    maze = [
        ["#" for _ in range(width)]
        for _ in range(height)
    ]

    generation_events = []

    def carve_cell(row, col):
        maze[row][col] = "."
        generation_events.append(
            ("carve", row, col)
        )

    def divide(top, bottom, left, right):

        # Stop if the region is too small to divide.
        if bottom - top < 2 or right - left < 2:
            return

        region_height = bottom - top
        region_width = right - left

        # Choose orientation based on the shape of the region.
        if region_width > region_height:
            horizontal = False
        elif region_height > region_width:
            horizontal = True
        else:
            horizontal = random.choice([True, False])

        if horizontal:

            # Choose a row where the wall will be placed.
            possible_walls = list(
                range(top + 1, bottom, 2)
            )

            if not possible_walls:
                return

            wall_row = random.choice(possible_walls)

            # Choose a gap in the wall.
            possible_doors = list(
                range(left, right + 1, 2)
            )

            if not possible_doors:
                return

            door_col = random.choice(possible_doors)

            # Build the horizontal wall.
            for col in range(left, right + 1):

                if col == door_col:
                    continue

                maze[wall_row][col] = "#"

            # Recursively divide the two regions.
            divide(
                top,
                wall_row - 1,
                left,
                right
            )

            divide(
                wall_row + 1,
                bottom,
                left,
                right
            )

        else:

            # Choose a column where the wall will be placed.
            possible_walls = list(
                range(left + 1, right, 2)
            )

            if not possible_walls:
                return

            wall_col = random.choice(possible_walls)

            # Choose a gap in the wall.
            possible_doors = list(
                range(top, bottom + 1, 2)
            )

            if not possible_doors:
                return

            door_row = random.choice(possible_doors)

            # Build the vertical wall.
            for row in range(top, bottom + 1):

                if row == door_row:
                    continue

                maze[row][wall_col] = "#"

            # Recursively divide the two regions.
            divide(
                top,
                bottom,
                left,
                wall_col - 1
            )

            divide(
                top,
                bottom,
                wall_col + 1,
                right
            )

    # -------------------------------------------------
    # 1. Create an open logical area
    # -------------------------------------------------

    # Open every cell inside the outer boundary.
    for row in range(1, height - 1):
        for col in range(1, width - 1):
            maze[row][col] = "."

    # -------------------------------------------------
    # 2. Apply Recursive Division
    # -------------------------------------------------

    divide(
        1,
        height - 2,
        1,
        width - 2
    )

    # -------------------------------------------------
    # 3. Convert the final maze into carving events
    # -------------------------------------------------

    # Reset to completely closed maze.
    final_maze = [
        ["#" for _ in range(width)]
        for _ in range(height)
    ]

    # Outer boundary stays closed.
    # Every open cell in the generated maze becomes
    # a carving event.
    for row in range(1, height - 1):
        for col in range(1, width - 1):

            if maze[row][col] == ".":

                final_maze[row][col] = "."

                generation_events.append(
                    ("carve", row, col)
                )

    # Copy final maze.
    maze = final_maze

    return maze, generation_events