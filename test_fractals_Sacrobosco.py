import matplotlib.pyplot as plt
from matplotlib.colors import is_color_like

from fractals_Sacrobosco import (
    SierpinskiTriangle,
    KochSnowflake,
    KochAntiSnowflake
)


def get_depth():
    while True:
        try:
            depth = int(input("Enter depth (0-6): "))

            if 0 <= depth <= 6:
                return depth

            print("Depth must be between 0 and 6.")

        except ValueError:
            print("Please enter a valid integer.")


def get_size():
    while True:
        try:
            size = float(input("Enter size (0.5-4): "))

            if 0.5 <= size <= 4:
                return size

            print("Size must be between 0.5 and 4.")

        except ValueError:
            print("Please enter a valid number.")


def get_colour():
    while True:
        colour = input("Enter colour (e.g. blue, violet, green, red, pink, gold, orange, black): ")

        if is_color_like(colour):
            return colour

        print("Invalid colour. Please try again.")

def get_line_width():
    while True:
        try:
            line_width = int(input("Enter line width (0-6): "))

            if  0 <= line_width <= 6:
                return line_width

            print("Depth must be between 0 and 6.")
        except ValueError:
            print("Please enter a valid integer.")


sierpinski = SierpinskiTriangle(
    depth=5,
    size=2,
    colour="violet"
)

snowflake = KochSnowflake(
    depth=4,
    size=2,
    colour="blue",
    line_width=1.5
)

antisnowflake = KochAntiSnowflake(
    depth=4,
    size=2,
    colour="purple",
    line_width=1.2
)


sierpinski.plot()
snowflake.plot()
antisnowflake.plot()

plt.show()


depth = get_depth()
size = get_size()
colour = get_colour()
line_width = get_line_width()

sierpinski = SierpinskiTriangle(
    depth=depth,
    size=size,
    colour=colour
)

snowflake = KochSnowflake(
    depth=depth,
    size=size,
    colour=colour,
    line_width=1.5
)

antisnowflake = KochAntiSnowflake(
    depth=depth,
    size=size,
    colour=colour,
    line_width=1.5
)


sierpinski.plot()
snowflake.plot()
antisnowflake.plot()

plt.show()