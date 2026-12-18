# Python CLI calculator

A small example of separating arithmetic from terminal output. [operation.py](operation.py) returns a value and [main.py](main.py) prints it.

## Run the example

Requires Python 3.10 or later for structural pattern matching. No packages to install.

```sh
git clone https://github.com/kolisagar-212-970-4133/CLI-Calculator.git
cd CLI-Calculator
python3 main.py
python3 -m unittest -v
```

The demo runs a fixed subtraction and prints `Result of 5 and 1 is 4`. It does not prompt for input. On Windows, substitute `py` for `python3`.

## Try another calculation

From a Python shell in the project directory, import the function directly.

```python
from operation import calcy

calcy("div", 5, 2)  # 2.5
calcy("mod", 5, 2)  # 1
calcy("pow", 5, 2)  # 25
```

The other operation names are `add`, `sub` and `mul`. An unknown operation returns `"Invalid operation"`. Division and modulo by zero raise `ZeroDivisionError`.

[Tests](test_operation.py) cover all six operations and both error behaviours.
