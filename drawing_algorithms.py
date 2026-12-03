
import math


def dda_line(x1, y1, x2, y2):
    """
    DDA Line Drawing Algorithm

    Input:
        (x1, y1): Starting point
        (x2, y2): Ending point

    Output:
        List of integer pixel coordinates
    """

    # Calculate differences
    dx = x2 - x1
    dy = y2 - y1

    # Calculate number of steps
    steps = max(abs(dx), abs(dy))

    # Handle a line consisting of one point
    if steps == 0:
        return [(int(x1), int(y1))]

    # Calculate increments
    x_increment = dx / steps
    y_increment = dy / steps

    # Initial coordinates
    x = float(x1)
    y = float(y1)

    pixels = []

    # Generate pixels
    for i in range(steps + 1):

        pixel_x = math.floor(x + 0.5)
        pixel_y = math.floor(y + 0.5)

        pixels.append((pixel_x, pixel_y))

        x += x_increment
        y += y_increment

    return pixels
