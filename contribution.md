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

If the `.plot()` method supports the `save_path` parameter, you can
