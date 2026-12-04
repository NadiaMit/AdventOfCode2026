# helpers for logic related things for all puzzles

def in_bounds(pos, input_map):
    """Check whether a position is inside a map."""
    y, x = pos
    return 0 <= x < len(input_map) and 0 <= y < len(input_map[0])


def print_map(input_map: list[list[object]]):
    """Print a map."""
    result = ""
    for row in input_map:
        result += "".join(str(cell) for cell in row) + "\n"
    print(result)

def print_bool_map(input_map: list[list[bool]]):
    """Print a map."""
    result = ""
    for row in input_map:
        for cell in row:
            result += "1" if cell else "0"
        result += "\n"
    print(result)


def euclidean_distance_2d(pos_1, pos_2):
    """Calculate the Euclidean distance between two 2D points."""
    x_1, y_1 = pos_1
    x_2, y_2 = pos_2
    return ((x_1 - x_2) ** 2 + (y_1 - y_2) ** 2) ** 0.5


def euclidean_distance_3d(pos_1, pos_2):
    """Calculate the Euclidean distance between two 3D points."""
    x_1, y_1, z_1 = pos_1
    x_2, y_2, z_2 = pos_2
    return ((x_1 - x_2) ** 2 + (y_1 - y_2) ** 2 + (z_1 - z_2) ** 2) ** 0.5

