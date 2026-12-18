""" A demonstration of the fractals_Sacrobosco library.
It first plots the three fractals with fixed settings, then asks for a depth,
size and colour and plots them again."""


import matplotlib.pyplot as plt
from matplotlib.colors import is_color_like
from Sacrobasco_Project.fractals import (SierpinskiTriangle, KochSnowflake, KochAntiSnowflake)
def get_depth():
    """Asks for a depth until a valid one is entered, and returns it as a whole number from 0 to 6."""
    while True:
        try:
            depth = int(input("Enter depth (0-6): "))
            if 0 <= depth <= 6:
                return depth
            print("Depth must be between 0 and 6.")
        except ValueError:
            print("Please enter a valid integer.")
def get_size():
    """Asks for a size until a valid one is entered, and returns it as a number from 0.5 to 4."""
    while True:
        try:
            size = float(input("Enter size (0.5-4): "))
            if 0.5 <= size <= 4:
                return size
            print("Size must be between 0.5 and 4.")
        except ValueError:
            print("Please enter a valid number.")
def get_color():
    """Asks for a colour until one that matplotlib recognises is entered, and returns it as a string."""
    while True:
        colour = input("Enter colour (e.g. blue, violet, green, red, pink, orange, black): ")
        if is_color_like(colour):
            return colour
        print("Invalid colour. Please try again.")
def get_line_width():
    """Asks for a line width until a valid one is entered, and returns it as a whole number from 0 to 6."""
    while True:
        try:
            line_width = int(input("Enter line width (0-6): "))
            if 0 <= line_width <= 6:
                return line_width
            print("Depth must be between 0 and 6.")
        except ValueError:
            print("Please enter a valid integer.")

sierpinski = SierpinskiTriangle(depth=5, size=2, colour="pink")
snowflake = KochSnowflake(depth=4, size=2, colour="blue", line_width=1.5)
antisnowflake = KochAntiSnowflake(depth=4, size=2, colour="aqua", line_width=1.2)

sierpinski.plot()
snowflake.plot()
antisnowflake.plot()
plt.show()

depth = get_depth()
size = get_size()
colour = get_color()
line_width = get_line_width()

sierpinski = SierpinskiTriangle(depth, size, colour)
snowflake = KochSnowflake(depth, size, colour, line_width)
antisnowflake = KochAntiSnowflake(depth, size, colour, line_width)

sierpinski.plot()
snowflake.plot()
antisnowflake.plot()
plt.show()