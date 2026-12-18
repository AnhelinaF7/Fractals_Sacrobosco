Sierpinski Triangle – demonstrates recursive geometric patterns.
Koch Snowflake – explores recursive curve construction.
Koch Anti-Snowflake – explores recursive curve construction.

# Installation and Usage Guide

## 1. Requirements

Before using the project, make sure you have installed:

- Python 3.10 or newer
- pip (Python package installer)
- An IDE or code editor (e.g. PyCharm or Visual Studio Code)

## 2. Installation

### Step 1: Clone or download the project

Download the project from GitHub or clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd <project-folder>
```

### Step 2: Create a virtual environment (recommended)

Create a virtual environment to keep project dependencies separate:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install the required libraries

Install the required Python libraries using pip:

```bash
pip install numpy matplotlib
```

The project uses:

- **NumPy** – for mathematical calculations and numerical operations.
- **Matplotlib** – for generating and displaying fractal visualisations.

## 3. Project Files

The project contains the following main files:

| File | Description |
|---|---|
| `fractals_Sacrobosco.py` | Contains the fractal classes and their methods. |
| `test_fractals_Sacrobosco.py` | Demonstrates how to create, configure and display the fractals. |

## 4. Running the Project

To run the example test file, execute:

```bash
python test_fractals_Sacrobosco.py
```

The program allows users to enter parameters for each fractal, including:

- **Depth** – controls the number of recursive iterations and the level of detail.
- **Size** – controls the overall size of the fractal.
- **Colour** – determines the colour of the visualisation.
- **Line_width** – controls the number of line width.

The program then generates and displays the following fractals:

1. Sierpinski Triangle
2. Koch Snowflake
3. Koch Anti-Snowflake

## 5. Writing Your Own Tests

You can create your own Python file to experiment with the fractals and their parameters.

### Step 1: Create a new Python file

For example:

```text
my_fractal_test.py
```

### Step 2: Import the fractal classes

```python
import matplotlib.pyplot as plt

from fractals_Sacrobosco import (
    SierpinskiTriangle,
    KochSnowflake,
    KochAntiSnowflake
)
```

### Step 3: Create a fractal object

For example, to create a Sierpinski Triangle:

```python
sierpinski = SierpinskiTriangle(
    depth=5,
    size=2,
    colour="violet"
)
```

To create a Koch Snowflake:

```python
snowflake = KochSnowflake(
    depth=4,
    size=2,
    colour="blue",
    line_width=1.5
)
```

To create a Koch Anti-Snowflake:

```python
antisnowflake = KochAntiSnowflake(
    depth=4,
    size=2,
    colour="purple",
    line_width=1.5
)
```

### Step 4: Display your fractal

Use the `.plot()` method to generate the visualisation:

```python
sierpinski.plot()
snowflake.plot()
antisnowflake.plot()

plt.show()
```

### Step 5: Experiment with parameters

You can change the parameters to explore how they affect the fractal.

For example:

```python
sierpinski = SierpinskiTriangle(
    depth=6,
    size=3,
    colour="red"
)
```

Try experimenting with:

- Different depth values.
- Different sizes.
- Different colours.
- Different line widths (for Koch Snowflake and Koch Anti-Snowflake).

Make sure that the parameter values satisfy the validation rules implemented in the corresponding fractal classes.

## 6. Saving Fractal Visualisations

All three fractal classes support saving visualisations using the save_path parameter in their .plot() methods.

The dpi parameter controls the resolution of the saved image and has a default value of 150.

Example: Saving a Sierpinski Triangle

sierpinski = SierpinskiTriangle(
    depth=5,
    size=2,
    colour="violet"
)

sierpinski.plot(save_path="sierpinski_triangle.png")

Saving the Koch Snowflake and Koch Anti-Snowflake

The same method can be used for the other fractals:

snowflake.plot(save_path="koch_snowflake.png")

antisnowflake.plot(save_path="koch_anti_snowflake.png")

Changing the Image Resolution

The dpi parameter can be increased to produce a higher-resolution image.

For example:

sierpinski.plot(
    save_path="sierpinski_triangle.png",
    dpi=300
)

The saved images can then be used in reports, presentations or other project documentation.

## 7. Refrences

https://mathworld.wolfram.com/KochSnowflake.html 

https://mathworld.wolfram.com/KochAntisnowflake.html 

https://mathworld.wolfram.com/SierpinskiSieve.html 

https://understanding-recursion.readthedocs.io/en/latest/14%20Sierpinski.html 

https://vknight.org/pfm/building-tools/03-objects/introduction/main.html 

https://vknight.org/pfm/building-tools/05-modularisation/introduction/main.html 

https://vknight.org/pfm/building-tools/06-documentation/introduction/main.html 

https://vknight.org/pfm/building-tools/07-testing/introduction/main.html 

https://docs.python.org/3/tutorial/classes.html 

https://peps.python.org/pep-0008/ 

https://docs.python.org/3/builtins/exceptions.html 

https://numpy.org/doc/2.5/user/absolute_beginners.html 

https://numpy.org/doc/2.5/user/basics.creation.html 

https://numpy.org/doc/2.5/reference/routines.math.html 

https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html 

https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html 

https://fractalfoundation.org/resources/what-are-fractals/ 

https://matplotlib.org/stable/api/colors_api.html 

https://matplotlib.org/stable/api/pyplot_summary.html 
