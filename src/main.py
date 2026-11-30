"""Find and remove one minimum-energy vertical seam.

Images are rectangular lists of rows containing grayscale numbers or RGB tuples.
Energy matrices are rectangular lists of rows containing numbers.
"""


def _dimensions(grid):
    if len(grid) == 0 or len(grid[0]) == 0:
        raise ValueError("The grid must contain at least one row and one column")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("All rows must have the same length")
    return len(grid), width


def _difference(first, second):
    """Return the sum of absolute differences between pixel channels."""
    if isinstance(first, (int, float)) and isinstance(second, (int, float)):
        return abs(first - second)
    if (isinstance(first, (tuple, list)) and isinstance(second, (tuple, list))
            and len(first) == len(second) == 3):
        return sum(abs(a - b) for a, b in zip(first, second))
    raise ValueError("Pixels must be grayscale numbers or RGB triples")


def calculate_energy(image):
    """Calculate energy from horizontal and vertical neighboring pixels.

    At an edge, the pixel itself replaces the missing neighbor. RGB channel
    differences are added together. Higher differences give higher energy.
    """
    height, width = _dimensions(image)
    return [
        [
            _difference(image[row][max(0, col - 1)],
                        image[row][min(width - 1, col + 1)])
            + _difference(image[max(0, row - 1)][col],
                          image[min(height - 1, row + 1)][col])
            for col in range(width)
        ]
        for row in range(height)
    ]


def find_seam(energy):
    """Return (column indices, total energy) for a minimum-energy seam.

    Ties are resolved by choosing the leftmost bottom pixel, then the leftmost
    predecessor at each step.
    """
    height, width = _dimensions(energy)
    costs = [list(energy[0])] + [[0] * width for _ in range(height - 1)]
    parents = [[None] * width for _ in range(height)]

    for row in range(1, height):
        for col in range(width):
            candidates = range(max(0, col - 1), min(width, col + 2))
            previous = min(candidates, key=lambda p: (costs[row - 1][p], p))
            costs[row][col] = energy[row][col] + costs[row - 1][previous]
            parents[row][col] = previous

    col = min(range(width), key=lambda c: (costs[-1][c], c))
    total = costs[-1][col]
    seam = [0] * height
    for row in range(height - 1, -1, -1):
        seam[row] = col
        col = parents[row][col]
    return seam, total


def find_seam_recursive(energy):
    """Enumerate all seams as a baseline and return (seam, total energy)."""
    height, width = _dimensions(energy)
    best_seam = None
    best_cost = None

    def visit(row, col, seam, cost):
        nonlocal best_seam, best_cost
        seam.append(col)
        cost += energy[row][col]
        if row == height - 1:
            if (best_cost is None or cost < best_cost
                    or (cost == best_cost and tuple(reversed(seam))
                        < tuple(reversed(best_seam)))):
                best_cost = cost
                best_seam = seam.copy()
        else:
            for next_col in range(max(0, col - 1), min(width, col + 2)):
                visit(row + 1, next_col, seam, cost)
        seam.pop()

    for col in range(width):
        visit(0, col, [], 0)
    return best_seam, best_cost


def remove_seam(image, seam):
    """Return a new image with the given vertical seam removed."""
    height, width = _dimensions(image)
    if width < 2:
        raise ValueError("The image must have at least two columns to remove a seam")
    if (len(seam) != height
            or any(not isinstance(col, int) or not 0 <= col < width for col in seam)
            or any(abs(a - b) > 1 for a, b in zip(seam, seam[1:]))):
        raise ValueError("The seam must contain one connected column per row")
    return [list(row[:col]) + list(row[col + 1:])
            for row, col in zip(image, seam)]


def carve_one_seam(image):
    """Calculate energy, find one seam, and return (new image, seam, cost)."""
    seam, cost = find_seam(calculate_energy(image))
    return remove_seam(image, seam), seam, cost
