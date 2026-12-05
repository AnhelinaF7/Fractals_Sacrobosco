import matplotlib.pyplot as plt

from light_fractals_Sacrobosco import (
    SierpinskiTriangle,
    KochSnowflake,
    KochAntiSnowflake
)

depth = int(input("Enter depth (0-6): "))

size = float(input("Enter size (0.5-4): "))

colour = input("Enter colour (e.g. blue, violet, green, red, pink, gold, orange, black): ")

line_width = int(input("Enter line width (0-6): "))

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