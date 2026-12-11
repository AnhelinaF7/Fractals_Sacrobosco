import matplotlib.pyplot as plt
from Sacrobasco_Project.light_fractals import (SierpinskiTriangle, KochSnowflake, KochAntiSnowflake)

depth = int(input("Enter depth (0-6): "))
size = float(input("Enter size (0.5-4): "))
colour = input("Enter colour (e.g. blue, violet, green, red, pink, orange, black): ")
line_width = int(input("Enter line width (0-6): "))

sierpinski = SierpinskiTriangle(depth, size, colour)
snowflake = KochSnowflake(depth, size, colour, line_width)
antisnowflake = KochAntiSnowflake(depth, size, colour, line_width)

sierpinski.plot()
snowflake.plot()
antisnowflake.plot()
plt.show()