import numpy as np
import matplotlib.pyplot as plt

class KochAntiSnowflake:

    """A Koch anti-snowflake. It starts with a triangle and, at each iteration,
    replaces the middle third of every side with two sides of a smaller triangle that point inwards.
    The depth is how many times this is repeated (a depth of 0 is just a triangle),
    the size is the side length of the starting triangle,
    and the colour and line width control how the shape is drawn."""

    def __init__(self, depth=3, size=2.0, colour="blue", line_width=1.5):
        self.depth = depth
        self.size = size
        self.colour = colour
        self.line_width = line_width
        self._validate_parameters()
    def _validate_parameters(self):
        """Checks the parameters and raises a ValueError if any of them are invalid
        (for example a negative depth)."""

        if (isinstance(self.depth, bool) or not isinstance(self.depth, (int, np.integer)) or self.depth < 0):
            raise ValueError("depth must be a non-negative integer.")
        if (isinstance(self.size, bool) or not np.isscalar(self.size) or not np.isfinite(self.size) or self.size <= 0):
            raise ValueError("size must be a positive finite number.")
        if (isinstance(self.line_width, bool) or not np.isscalar(self.line_width) or not np.isfinite(self.line_width) or self.line_width <= 0):
            raise ValueError("line_width must be a positive finite number.")
        if not isinstance(self.colour, str):
            raise ValueError("colour must be a string.")
    def _generate_next_iteration(self, points):
        """Does one iteration of the construction. It takes the points of the current shape as a numpy array,
        with the first point repeated at the end, and splits each segment into thirds.
        The middle third is replaced by two sides of a triangle, found by rotating it by 60 degrees,
        and the points of the new shape are returned as a numpy array.
        The bumps only point inwards if the points go around the shape anticlockwise."""

        new_points = []
        angle = np.radians(60)
        rotation = np.array([ [np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)] ])
        for i in range(len(points) -1):
            p1 = points[i]
            p2 = points[i + 1]
            one_third = p1 + (p2 - p1) / 3
            two_thirds = p1 + 2 * (p2 - p1) / 3
            direction = two_thirds - one_third
            peak = one_third + rotation @ direction
            new_points.extend([p1, one_third, peak, two_thirds])
        new_points.append(points[-1])
        return np.asarray(new_points, dtype=float)
    def calculate(self):
        """Calculates the points of the anti-snowflake by starting with a triangle and repeating the construction
        `depth` times. It returns a numpy array of the x and y coordinates in the order they are drawn,
        which has 3 * (4 ** depth) + 1 points because the first point is repeated at the end to close the shape."""

        height = np.sqrt(3) * self.size / 2
        points = np.array([ [0.0, 0.0], [self.size, 0.0], [self.size / 2, height], [0.0, 0.0] ])
        for _ in range(self.depth):
            points = self._generate_next_iteration(points)
        return points
    def plot(self, title="Koch Anti-Snowflake", figsize=(8, 8), save_path=None, dpi=150):
        """Plots the anti-snowflake with the given title and figure size.
        If a save_path is given, the picture is saved there at the given dpi,
        otherwise it is not saved. The figure is not shown, so use plt.show()
        to display it. It returns the matplotlib figure and axes."""

        points = self.calculate()
        fig, ax = plt.subplots(figsize=figsize)
        height = np.sqrt(3) * self.size / 2
        centred_x = points[:, 0] - self.size / 2
        centred_y = points[:, 1] - height / 2
        ax.plot(centred_x, centred_y, color=self.colour, linewidth=self.line_width)
        ax.fill(centred_x, centred_y, color=self.colour, alpha=0.12)
        ax.set_xlim(-2.75, 2.75)
        ax.set_ylim(-2.75, 2.75)
        ax.set_title(title)
        ax.set_aspect("equal", adjustable="box")
        ax.axis("off")
        fig.tight_layout()
        if save_path is not None:
            fig.savefig(save_path, dpi=dpi, bbox_inches="tight")
        return fig, ax

class SierpinskiTriangle:

    """A Sierpinski triangle. It starts with a triangle and, at each iteration,
    replaces every triangle with three triangles of half the side length, leaving the middle one empty.
    The depth is how many times this is repeated (a depth of 0 is just the triangle),
    the size is the side length of the starting triangle, and the colour and background colour control how it is drawn."""

    def __init__(self, depth=5, size= 2.0, colour="pink", background_colour="white"):
        self.depth = depth
        self.size = size
        self.colour = colour
        self.background_colour = background_colour
        self._validate_parameters()

    def _validate_parameters(self):
        """Checks the parameters and raises a ValueError if any of them are invalid,
        for example a size of zero."""

        if (isinstance(self.depth, bool) or not isinstance(self.depth, (int, np.integer)) or self.depth < 0):
            raise ValueError("depth must be a non-negative integer.")
        if not np.isfinite(self.size) or self.size <= 0:
            raise ValueError("size must be a positive finite number.")
        if not isinstance(self.colour, str):
            raise ValueError("colour must be a string.")
        if not isinstance(self.background_colour, str):
            raise ValueError("background_colour must be a string.")

    def _midpoint(self, point1, point2):
        """Returns the point exactly halfway between the two points given."""

        return (point1 + point2) / 2

    def calculate(self):
        """Calculates the triangles of the Sierpinski triangle.
        Each iteration replaces every triangle with three smaller ones,
        found using the midpoints of its sides. It returns a list of (3 ** depth) triangles,
        where each triangle is a numpy array of its three corner points."""

        height = self.size * np.sqrt(3) / 2
        initial_triangle = np.array([ [-self.size / 2, -height / 3], [self.size / 2, -height / 3], [0, 2 * height / 3] ])
        triangles = [initial_triangle]
        for _ in range(self.depth):
            new_triangles = []
            for triangle in triangles:
                a, b, c = triangle
                ab = self._midpoint(a, b)
                bc = self._midpoint(b, c)
                ca = self._midpoint(c, a)
                new_triangles.extend([ np.array([a, ab, ca]), np.array([ab, b, bc]), np.array([ca, bc, c]) ])
            triangles = new_triangles
        return triangles

    def plot(self, title="Sierpinski Triangle", figsize=(9, 9), save_path=None, dpi=150, show_axes=False, colour=None, background_colour=None):
        """Plots the Sierpinski triangle with the given title and figure size.
        The axes are hidden unless show_axes is True. The colour and background_colour can
        be given to override the ones the object was created with.
        If a save_path is given, the picture is saved there at the given dpi. The figure is not shown, so use plt.show()
        to display it. It returns the matplotlib figure and axes."""

        selected_colour = colour or self.colour
        selected_background = (background_colour or self.background_colour)
        triangles = self.calculate()
        height = self.size * np.sqrt(3) / 2
        fig, ax = plt.subplots(figsize=figsize)
        ax.set_facecolor(selected_background)
        centred_triangles = [ triangle - np.array([0, height / 6]) for triangle in triangles ]
        for triangle in centred_triangles:
            closed_triangle = np.vstack([ triangle, triangle[0] ])
            ax.fill(closed_triangle[:,0], closed_triangle[:,1], color=selected_colour)
        margin = self.size * 0.2
        ax.set_xlim(-self.size / 2 - margin, self.size / 2 + margin)
        ax.set_ylim(-height / 2 - margin, height / 2 + margin)
        ax.set_title(title)
        ax.set_aspect("equal", adjustable="box")
        if show_axes:
            ax.set_xlabel("X")
            ax.set_ylabel("Y")
        else:
            ax.set_axis_off()
        fig.tight_layout()
        if save_path is not None:
            fig.savefig(save_path, dpi=dpi, bbox_inches="tight")
        return fig, ax

class KochSnowflake:

    """A Koch snowflake. It starts with a triangle and, at each iteration,
    replaces the middle third of every side with two sides of a smaller triangle that point outwards.
    The depth is how many times this is repeated (a depth of 0 is just the triangle).
    The size is the side length of the starting triangle, and the colour and line width control
    how the shape is drawn."""

    def __init__(self, depth=3, size= 2.0, colour="aqua", line_width=1.5):
            self.depth = depth
            self.size = size
            self.colour = colour
            self.line_width = line_width
            self._validate_parameters()

    def _validate_parameters(self):
        """Checks the parameters and raises a ValueError if any of them are invalid,
        for example a negative depth."""

        if isinstance(self.depth, bool) or not isinstance(self.depth, (int, np.integer)) or self.depth < 0:
            raise ValueError("depth must be a non-negative integer.")
        if not np.isfinite(self.size) or self.size <= 0:
            raise ValueError("size must be positive and finite.")
        if not np.isfinite(self.line_width) or self.line_width <= 0:
            raise ValueError("line_width must be positive.")
        if not isinstance(self.colour, str):
            raise ValueError("colour must be a string.")

    def calculate(self):
        """Calculates the points of the snowflake by starting with a triangle and repeating the
        construction `depth` times. The middle third of each side is rotated by -60 degrees to find
        the tip of the new triangle, which makes it point outwards. It returns a numpy array of the x and y
        coordinates in the order they are drawn, which has 3 * (4 ** depth) + 1 points because the first
        point is repeated at the end to close the shape."""

        height = self.size * np.sqrt(3) / 2
        points = [ np.array([0.0, 0.0]), np.array([self.size, 0.0]), np.array([self.size / 2, height]) ]
        for _ in range(self.depth):
            new_points = []
            for i in range (len(points)):
                p1 = points[i]
                p2 = points[(i + 1) % len(points)]
                vector = p2 - p1
                first = p1 + vector / 3
                second = p1 + 2 * vector / 3
                angle = -np.pi / 3
                rotation = np.array([ [np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)] ])
                peak = first + rotation @ (vector / 3)
                new_points.extend([ p1, first, peak, second ])
            points = new_points
        points.append(points[0])
        return np.array(points)

    def plot(self, colour=None, line_width=None, show_axes=False, title="Koch Snowflake", figsize=(9, 9), save_path=None, dpi=150):

        """Plots the snowflake with the given title and figure size.
        The colour and line_width can be given to override the ones the object was created with,
        and a ValueError is raised if the line width is not positive.
        The axes are hidden unless show_axes is True. The shape is shrunk and moved slightly so that it fits in the plot.
        If a save_path is given, the picture is saved there at the given dpi. The figure is not shown, so use plt.show()
        to display it. It returns the matplotlib figure and axes."""

        selected_colour = colour or self.colour
        selected_width = (line_width if line_width is not None else self.line_width)
        if (not np.isfinite(selected_width) or selected_width <= 0):
            raise ValueError("line_width must be positive.")
        points = self.calculate()
        centre = (points.min(axis = 0) + points.max(axis = 0)) / 2
        points = (points - centre) * 0.9 + centre
        points[:, 1] += self.size * 0.2
        fig, ax = plt.subplots(figsize=figsize)
        ax.plot(points[:,0], points[:, 1], color = selected_colour, linewidth = selected_width)
        margin = self.size * 0.2
        ax.set_xlim(-margin, self.size + margin)
        height = self.size * np.sqrt(3) / 2
        ax.set_ylim(-margin, height + margin)
        ax.set_title(title)
        ax.set_aspect("equal", adjustable = "box")
        if show_axes:
            ax.set_xlabel("X")
            ax.set_ylabel("Y")
        else:
            ax.set_axis_off()
        fig.tight_layout()
        if save_path is not None:
            fig.savefig(save_path, dpi=dpi, bbox_inches="tight")
        return fig, ax